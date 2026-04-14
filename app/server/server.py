import re
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import os
import sqlite3
from typing import List
from dotenv import load_dotenv

# Load .env file from server directory
load_dotenv()

from core import DB_PATH
from core.data_models import (
    FileUploadResponse,
    QueryRequest,
    QueryResponse,
    DatabaseSchemaResponse,
    InsightsRequest,
    InsightsResponse,
    HealthCheckResponse,
    PreCannedQuery,
    PreCannedQueriesResponse,
    TableSchema,
    ColumnInfo
)

# Import core modules
from core.file_processor import convert_csv_to_sqlite, convert_json_to_sqlite
from core.sql_processor import execute_sql_safely, get_database_schema
from core.insights import generate_insights

app = FastAPI(
    title="SQL Data Explorer",
    description="Upload data files and explore them with SQL queries",
    version="1.0.0"
)

# CORS configuration for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global app state
app_start_time = datetime.now()

# Ensure database directory exists
os.makedirs("db", exist_ok=True)


def sanitize_table_name(filename: str) -> str:
    """Derive a safe SQLite table name from a filename."""
    name = filename.rsplit('.', 1)[0]
    name = name.lower().replace(' ', '_').replace('-', '_')
    name = re.sub(r'[^a-z0-9_]', '', name)
    name = re.sub(r'^[0-9_]+', '', name)
    return name or 'uploaded_table'


def build_precanned_queries(table_name: str, columns: dict) -> List[PreCannedQuery]:
    """Generate pre-canned SQL queries for a given table and its columns."""
    queries = [
        PreCannedQuery(
            id=f"{table_name}_all",
            label="Show all rows",
            description=f"Select all rows from {table_name}",
            sql=f"SELECT * FROM [{table_name}]"
        ),
        PreCannedQuery(
            id=f"{table_name}_count",
            label="Count rows",
            description=f"Count total rows in {table_name}",
            sql=f"SELECT COUNT(*) AS total_rows FROM [{table_name}]"
        ),
        PreCannedQuery(
            id=f"{table_name}_first10",
            label="First 10 rows",
            description=f"Show the first 10 rows of {table_name}",
            sql=f"SELECT * FROM [{table_name}] LIMIT 10"
        ),
    ]

    # Add a distinct-values query for each text column
    for col_name, col_type in columns.items():
        if col_type.upper() in ('TEXT', 'VARCHAR', 'CHAR'):
            queries.append(PreCannedQuery(
                id=f"{table_name}_distinct_{col_name}",
                label=f"Distinct {col_name}",
                description=f"Show unique values in {col_name}",
                sql=f"SELECT DISTINCT [{col_name}] FROM [{table_name}] ORDER BY [{col_name}]"
            ))

    # Add numeric aggregation queries
    numeric_cols = [
        name for name, typ in columns.items()
        if typ.upper() in ('INTEGER', 'REAL', 'NUMERIC', 'FLOAT', 'DOUBLE')
    ]
    if numeric_cols:
        agg_parts = ", ".join(
            f"MIN([{c}]) AS min_{c}, MAX([{c}]) AS max_{c}, ROUND(AVG([{c}]), 2) AS avg_{c}"
            for c in numeric_cols
        )
        queries.append(PreCannedQuery(
            id=f"{table_name}_stats",
            label="Numeric stats",
            description=f"Min, max, and average for numeric columns in {table_name}",
            sql=f"SELECT {agg_parts} FROM [{table_name}]"
        ))

    return queries


@app.post("/api/upload", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)) -> FileUploadResponse:
    """Upload and convert .json or .csv file to SQLite table"""
    try:
        # Validate file type
        if not file.filename.endswith(('.csv', '.json')):
            raise HTTPException(400, "Only .csv and .json files are supported")

        # Generate safe table name from filename
        table_name = sanitize_table_name(file.filename)

        # Read file content
        content = await file.read()

        # Convert to SQLite based on file type
        if file.filename.endswith('.csv'):
            result = convert_csv_to_sqlite(content, table_name)
        else:
            result = convert_json_to_sqlite(content, table_name)

        return FileUploadResponse(
            table_name=result['table_name'],
            table_schema=result['schema'],
            row_count=result['row_count'],
            sample_data=result['sample_data']
        )
    except Exception as e:
        return FileUploadResponse(
            table_name="",
            table_schema={},
            row_count=0,
            sample_data=[],
            error=str(e)
        )


@app.post("/api/query", response_model=QueryResponse)
async def execute_query(request: QueryRequest) -> QueryResponse:
    """Execute a SQL query against the database"""
    try:
        start_time = datetime.now()
        result = execute_sql_safely(request.sql)
        execution_time = (datetime.now() - start_time).total_seconds() * 1000

        if result['error']:
            raise Exception(result['error'])

        return QueryResponse(
            sql=request.sql,
            results=result['results'],
            columns=result['columns'],
            row_count=len(result['results']),
            execution_time_ms=execution_time
        )
    except Exception as e:
        return QueryResponse(
            sql=request.sql if request.sql else "",
            results=[],
            columns=[],
            row_count=0,
            execution_time_ms=0,
            error=str(e)
        )


@app.get("/api/queries/{table_name}", response_model=PreCannedQueriesResponse)
async def get_precanned_queries(table_name: str) -> PreCannedQueriesResponse:
    """Get pre-canned SQL queries for a specific table"""
    schema = get_database_schema()
    table_info = schema['tables'].get(table_name)
    if not table_info:
        raise HTTPException(404, f"Table '{table_name}' not found")

    queries = build_precanned_queries(table_name, table_info['columns'])
    return PreCannedQueriesResponse(table_name=table_name, queries=queries)


@app.get("/api/schema", response_model=DatabaseSchemaResponse)
async def get_database_schema_endpoint() -> DatabaseSchemaResponse:
    """Get current database schema and table information"""
    try:
        schema = get_database_schema()
        tables = []

        for table_name, table_info in schema['tables'].items():
            columns = []
            for col_name, col_type in table_info['columns'].items():
                columns.append(ColumnInfo(
                    name=col_name,
                    type=col_type,
                    nullable=True,
                    primary_key=False
                ))

            tables.append(TableSchema(
                name=table_name,
                columns=columns,
                row_count=table_info.get('row_count', 0),
                created_at=datetime.now()  # Simplified for v1
            ))

        return DatabaseSchemaResponse(
            tables=tables,
            total_tables=len(tables)
        )
    except Exception as e:
        return DatabaseSchemaResponse(
            tables=[],
            total_tables=0,
            error=str(e)
        )


@app.post("/api/insights", response_model=InsightsResponse)
async def generate_insights_endpoint(request: InsightsRequest) -> InsightsResponse:
    """Generate statistical insights for table columns"""
    try:
        insights = generate_insights(request.table_name, request.column_names)
        return InsightsResponse(
            table_name=request.table_name,
            insights=insights,
            generated_at=datetime.now()
        )
    except Exception as e:
        return InsightsResponse(
            table_name=request.table_name,
            insights=[],
            generated_at=datetime.now(),
            error=str(e)
        )


@app.get("/api/health", response_model=HealthCheckResponse)
async def health_check() -> HealthCheckResponse:
    """Health check endpoint with database status"""
    try:
        # Check database connection
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        conn.close()

        uptime = (datetime.now() - app_start_time).total_seconds()

        return HealthCheckResponse(
            status="ok",
            database_connected=True,
            tables_count=len(tables),
            uptime_seconds=uptime
        )
    except Exception as e:
        return HealthCheckResponse(
            status="error",
            database_connected=False,
            tables_count=0,
            uptime_seconds=0
        )


@app.delete("/api/table/{table_name}")
async def delete_table(table_name: str):
    """Delete a table from the database"""
    try:
        # Validate table name to prevent SQL injection
        if not table_name.replace('_', '').isalnum():
            raise HTTPException(400, "Invalid table name")

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Check if table exists
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,)
        )
        if not cursor.fetchone():
            conn.close()
            raise HTTPException(404, f"Table '{table_name}' not found")

        # Drop the table (name validated above as alphanumeric + underscore)
        cursor.execute(f"DROP TABLE IF EXISTS [{table_name}]")
        conn.commit()
        conn.close()

        return {"message": f"Table '{table_name}' deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, f"Error deleting table: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
