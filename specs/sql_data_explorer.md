# SQL Data Explorer

## Project Overview
Build a SQL Data Explorer MVP that lets users upload data files and explore them with SQL.

**Tech Stack:**
- Frontend: Vite + Vanilla TypeScript (modern dev experience, type safety, zero framework complexity)
- Backend: Python FastAPI + uv (fast dependency management, type safety, auto docs)
- Database: SQLite (portable, zero setup)

**MVP Core Flow:**
1. User drags/drops .json or .csv file → Convert to SQLite table
2. User selects a pre-canned query or writes custom SQL → Execute query → Render table

**No external API keys or cloud credentials required.** The application runs entirely locally.

## Architecture

```
app/
    client/
        package.json               # Node dependencies
        vite.config.ts            # Vite configuration (proxy /api → backend)
        tsconfig.json             # TypeScript configuration
        index.html                # Main HTML template
        public/
            sample-data/          # Sample CSV/JSON files for quick start
        src/
            main.ts               # Entry point — all UI logic
            api/
                client.ts         # API client (fetch wrapper + typed methods)
            types.d.ts            # Global TypeScript type definitions
            style.css             # All styles

    server/
        server.py                 # FastAPI app + all API routes
        pyproject.toml            # Python dependencies (managed with uv)
        core/
            __init__.py           # DB_PATH constant
            data_models.py        # Pydantic request/response models
            file_processor.py     # File upload → SQLite conversion
            sql_processor.py      # SQL execution and schema introspection
            insights.py           # Column-level statistical insights
        tests/
            core/
                test_file_processor.py
                test_sql_processor.py
            assets/               # Test fixture files (CSV, JSON)
        db/
            database.db           # SQLite database (created at runtime)
```

## API Endpoints

### POST /api/upload
Upload a .csv or .json file and convert it to a SQLite table.

**Request:** `multipart/form-data` with a `file` field

**Response:** `FileUploadResponse`
```json
{
  "table_name": "products",
  "table_schema": {"product_id": "INTEGER", "name": "TEXT", "price": "REAL"},
  "row_count": 32,
  "sample_data": [{"product_id": 1, "name": "Laptop", "price": 999.99}],
  "error": null
}
```

### POST /api/query
Execute a SQL query against the database. Only SELECT queries are allowed — dangerous keywords (DROP, DELETE, UPDATE, etc.) are blocked via word-boundary regex matching.

**Request:** `QueryRequest`
```json
{
  "sql": "SELECT * FROM products WHERE price > 100"
}
```

**Response:** `QueryResponse`
```json
{
  "sql": "SELECT * FROM products WHERE price > 100",
  "results": [{"product_id": 1, "name": "Laptop", "price": 999.99}],
  "columns": ["product_id", "name", "price"],
  "row_count": 1,
  "execution_time_ms": 2.3,
  "error": null
}
```

### GET /api/queries/{table_name}
Get pre-canned SQL queries for a specific table. Queries are dynamically generated based on the table's columns and types.

**Response:** `PreCannedQueriesResponse`
```json
{
  "table_name": "products",
  "queries": [
    {"id": "products_all", "label": "Show all rows", "description": "Select all rows from products", "sql": "SELECT * FROM [products]"},
    {"id": "products_count", "label": "Count rows", "description": "Count total rows in products", "sql": "SELECT COUNT(*) AS total_rows FROM [products]"},
    {"id": "products_first10", "label": "First 10 rows", "description": "Show the first 10 rows of products", "sql": "SELECT * FROM [products] LIMIT 10"},
    {"id": "products_distinct_category", "label": "Distinct category", "description": "Show unique values in category", "sql": "SELECT DISTINCT [category] FROM [products] ORDER BY [category]"},
    {"id": "products_stats", "label": "Numeric stats", "description": "Min, max, and average for numeric columns", "sql": "SELECT MIN([price]) AS min_price, MAX([price]) AS max_price, ROUND(AVG([price]), 2) AS avg_price FROM [products]"}
  ]
}
```

### GET /api/schema
Get the current database schema and table information.

**Response:** `DatabaseSchemaResponse`
```json
{
  "tables": [
    {
      "name": "products",
      "columns": [
        {"name": "product_id", "type": "INTEGER", "nullable": true, "primary_key": false},
        {"name": "name", "type": "TEXT", "nullable": true, "primary_key": false}
      ],
      "row_count": 32,
      "created_at": "2026-04-10T12:00:00"
    }
  ],
  "total_tables": 1,
  "error": null
}
```

### POST /api/insights
Generate statistical insights for table columns.

**Request:** `InsightsRequest`
```json
{
  "table_name": "products",
  "column_names": ["price", "category"]
}
```

**Response:** `InsightsResponse`
```json
{
  "table_name": "products",
  "insights": [
    {
      "column_name": "price",
      "data_type": "REAL",
      "unique_values": 30,
      "null_count": 0,
      "min_value": 12.99,
      "max_value": 899.99,
      "avg_value": 215.45,
      "most_common": [{"value": 29.99, "count": 3}]
    }
  ],
  "generated_at": "2026-04-10T12:00:00",
  "error": null
}
```

### GET /api/health
Health check with database status.

**Response:** `HealthCheckResponse`
```json
{
  "status": "ok",
  "database_connected": true,
  "tables_count": 2,
  "version": "1.0.0",
  "uptime_seconds": 123.4
}
```

### DELETE /api/table/{table_name}
Delete a table from the database. Table name is validated as alphanumeric + underscore only.

## Data Models

### Python (Pydantic) — `app/server/core/data_models.py`

All models use Pydantic BaseModel for automatic validation and serialization.

```python
class QueryRequest(BaseModel):
    sql: str = Field(..., description="SQL query to execute")

class QueryResponse(BaseModel):
    sql: str
    results: List[Dict[str, Any]]
    columns: List[str]
    row_count: int
    execution_time_ms: float
    error: Optional[str] = None

class PreCannedQuery(BaseModel):
    id: str
    label: str
    description: str
    sql: str

class PreCannedQueriesResponse(BaseModel):
    table_name: str
    queries: List[PreCannedQuery]

class FileUploadResponse(BaseModel):
    table_name: str
    table_schema: Dict[str, str]
    row_count: int
    sample_data: List[Dict[str, Any]]
    error: Optional[str] = None
```

### TypeScript — `app/client/src/types.d.ts`

TypeScript interfaces mirror the Pydantic models exactly. These are global declarations (no import required).

```typescript
interface QueryRequest {
  sql: string;
}

interface QueryResponse {
  sql: string;
  results: Record<string, any>[];
  columns: string[];
  row_count: number;
  execution_time_ms: number;
  error?: string;
}

interface PreCannedQuery {
  id: string;
  label: string;
  description: string;
  sql: string;
}

interface PreCannedQueriesResponse {
  table_name: string;
  queries: PreCannedQuery[];
}
```

## Core Backend Modules

### `core/__init__.py`
Exports `DB_PATH = "db/database.db"` — the single source of truth for the database location.

### `core/file_processor.py`
- `convert_csv_to_sqlite(csv_content: bytes, table_name: str)` — parse CSV with pandas, clean column names, write to SQLite
- `convert_json_to_sqlite(json_content: bytes, table_name: str)` — parse JSON array, validate structure, write to SQLite
- Column names are cleaned: lowercased, spaces/hyphens replaced with underscores
- Table names are sanitized in `server.py` before reaching these functions

### `core/sql_processor.py`
- `execute_sql_safely(sql_query: str)` — block dangerous keywords via word-boundary regex, execute SELECT queries only
- `get_database_schema()` — introspect all tables, columns, types, and row counts
- Dangerous keywords: DROP, DELETE, TRUNCATE, UPDATE, INSERT, ALTER, CREATE, REPLACE, ATTACH, DETACH

### `core/insights.py`
- `generate_insights(table_name, column_names)` — compute per-column statistics: unique values, null count, min/max/avg for numerics, most common values

## Frontend

### UI Layout
```
┌─────────────────────────────────────┐
│  SQL Query Input                    │ ← SQL textarea (autofocus)
│  [Run Query] [Upload Data]          │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  Quick Queries                      │ ← Pre-canned query chips per table
│  products: [Show all] [Count] ...   │
│  users:    [Show all] [Count] ...   │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  Query Results [Hide]               │ ← Results table
│  SQL: SELECT * FROM products ...    │
│  ┌──────────┬───────┬──────┐        │
│  │ name     │ price │ ...  │        │
│  ├──────────┼───────┼──────┤        │
│  │ Laptop   │ 999   │ ...  │        │
│  └──────────┴───────┴──────┘        │
│  32 rows returned in 2.3ms          │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  Available Tables                   │ ← Table list with column tags
│  products (32 rows, 6 columns)  [×] │
│  users (20 rows, 4 columns)     [×] │
└─────────────────────────────────────┘
```

### Key Interactions
- **Cmd/Ctrl+Enter** submits the SQL query
- **Pre-canned chip click** populates the textarea with that query's SQL
- **Upload Data** opens a modal with sample data buttons and drag/drop file upload
- **Table remove (×)** deletes the table after confirmation

## Proxy Configuration

Vite proxies `/api` requests to the FastAPI backend during development:

```typescript
// vite.config.ts
export default defineConfig({
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        secure: false
      }
    }
  }
})
```

## Key Commands

```bash
# Start both servers
./scripts/start.sh

# Stop all services
./scripts/stop_apps.sh

# Install frontend dependencies
cd app/client && npm install

# Install backend dependencies
cd app/server && uv sync

# Run backend tests
cd app/server && uv run --extra dev pytest

# Run backend tests (verbose)
cd app/server && uv run --extra dev pytest -v
```

## Sample Data

The `app/client/public/sample-data/` directory contains:
- `users.json` — 20 users with signup dates (loaded via "Users Data" button)
- `products.csv` — 32 products with prices and categories (loaded via "Product Inventory" button)
- `orders_(32).csv` — 32 orders with shipping and delivery status

Test fixtures in `app/server/tests/assets/`:
- `test_users.csv` — 4 users for unit tests
- `test_products.json` — 3 products for unit tests
- `column_names.csv` — tests column name cleaning (spaces, hyphens)
- `invalid.csv` — malformed CSV with mismatched column counts
