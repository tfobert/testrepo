# agentic-engineering-2

> Closing the impact gap with the 12 force multipliers

## Lesson: The 12 Force Multipliers

This lesson introduces the complete framework for maximizing agent autonomy: four in-agent force multipliers (the Core Four) and eight in-codebase force multipliers. You'll learn to diagnose force multiplier gaps, measure progress with four diagnostic KPIs (Size, Attempts, Streak, Presence), and systematically close the impact gap between your work and your agent's work.

## What's In This Repo

A full-stack SQL Data Explorer application. Users upload CSV or JSON files, the backend converts them into SQLite tables, and the frontend provides pre-canned queries and a SQL editor to explore the data. The codebase serves as the hands-on environment for implementing and measuring each force multiplier.

## Project Structure

```
ae-2/
├── .kiro/
│   ├── agents/          # Agent configuration (default.json)
│   ├── settings/         # CLI settings
│   ├── steering/         # (empty — no steering docs yet)
│   └── templates/        # Reusable prompt templates
├── app/
│   ├── client/           # TypeScript + Vite frontend
│   └── server/           # Python FastAPI backend
├── scripts/              # start.sh, stop_apps.sh
├── specs/                # SDD spec (sql_data_explorer)
└── trees/                # (placeholder)
```

## Tech Stack

- Python 3.10+ with FastAPI and Uvicorn (backend)
- TypeScript with Vite (frontend)
- SQLite for data storage
- Pandas for data processing
- uv for Python dependency management
- npm for frontend dependency management

## Prerequisites

- Python 3.10+
- Node.js with npm
- [uv](https://docs.astral.sh/uv/) package manager
- Kiro CLI installed (`kiro-cli` or `kiro`)

No external API keys or cloud credentials are required. The application runs entirely locally.

## Getting Started

1. Start both frontend and backend:
   ```bash
   ./scripts/start.sh
   ```

2. Stop all services:
   ```bash
   ./scripts/stop_apps.sh
   ```

- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Kiro CLI Setup

This repo uses [Kiro CLI](https://kiro.dev) for agentic development.

### Agent: `default`
Base agent for SQL Data Explorer development. Uses `auto` model selection with tools for file I/O, bash execution, grep, glob, and code intelligence.

### Templates
- `@tools` — List all available built-in tools in bullet format
- `@prime` — Prime the codebase by running `git ls-files` and reading the README
- `@install` — Install dependencies and prime the codebase

## Key Concepts Covered

- The Core Four: Context, Model, Prompt, Tools
- Eight in-codebase force multipliers: Standard Output, Types, Architecture, Documentation, Commands & Scripts, Tests, Plans, ADWs
- Diagnostic KPIs: Size, Attempts, Streak, Presence
- The impact gap and how to close it
- Directive #2: Adopt Your Agent's Perspective
- Phase 2 Software Development Lifecycle (Plan, Code, Test, Review, Document)

## Related

- **Runbook**: Lesson 2 — The 12 Force Multipliers
- **Narrative**: The 12 Force Multipliers: Closing the Impact Gap
- **GitHub**: [CapNexus/agentic-engineering-2](https://github.com/CapNexus/agentic-engineering-2)
