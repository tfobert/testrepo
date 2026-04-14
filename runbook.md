---
module: 02
title: "The 12 Force Multipliers"
codebase: ae-2
level: Beginner
---

# Runbook — Module 02: The 12 Force Multipliers (Kiro CLI Edition)

**Module:** 02 — Foundations: The Agentic Paradigm
**Level:** Beginner
**Focus:** Hands-on walkthrough of the Core Four in-agent force multipliers and eight in-codebase force multipliers, demonstrating how to set up each one to maximize agent autonomy and close the impact gap using Kiro CLI.

## Strategic Context

The narrative established the "why" — you need agentic engineers to scale. This runbook walks the "how." Every force multiplier you implement directly reduces the impact gap: the difference between work quality your agent produces versus what you produce. When that gap is zero, your codebase runs itself.

We measure progress using four diagnostic KPIs: **Size** (features per prompt), **Attempts** (prompts needed to succeed), **Streak** (consecutive one-shot completions), and **Presence** (your engineering intervention). Better force multipliers move all four in the right direction.

## Prerequisites

- **Kiro CLI** installed and configured (`kiro` or `kiro-cli chat`)
- **GitHub CLI (`gh`)** installed and authenticated — used to create your own repository
  - macOS: `brew install gh`
  - Windows: `winget install --id GitHub.cli`
  - Linux: see [cli.github.com/manual/installation](https://cli.github.com/manual/installation)
  - After installing, run `gh auth login` and follow the prompts
- GitHub account with access to the ae-2 repository
- Node.js with npm for the frontend
- Python 3.10+ with `uv` for the backend
- SQLite (built-in with Python)
- Terminal access with git, bash, and standard development tools

No external API keys or cloud credentials are required. The application runs entirely locally.

## Learning Objectives

After completing this module, you will be able to:

- Enumerate and explain all 12 force multipliers: the Core Four (Context, Model, Prompt, Tools) plus eight in-codebase multipliers
- Map each force multiplier to its Kiro CLI implementation and the KPIs it impacts
- Establish baseline metrics (Size, Attempts, Streak, Presence) before optimization
- Diagnose force multiplier gaps in your codebase using the diagnostic map
- Implement each force multiplier hands-on and measure its impact on KPIs
- Understand that these principles transfer across tools — they're tool-agnostic fundamentals

## Phase 0: Establish Baseline Metrics

Before demonstrating each force multiplier, establish your baseline. You need something to measure against.

### Step 1: Define Your Task

Start with a concrete engineering task your agent should complete. For this module, use: **"Add a new feature to the data explorer that filters products by category with full backend support, database integration, tests, and documentation."**

This task will repeat throughout the runbook — each time you improve a force multiplier, you'll re-run it and measure the change in KPIs.

### Step 2: Measure Baseline KPIs

Before optimization, record these baseline metrics:

1. **Size:** How many features or logical units can your agent complete in a single prompt? For the baseline task (the full feature), record the number of components that shipped in one prompt attempt. (Example: Without proper force multipliers, maybe only the backend route ships; the test suite, documentation, and integration don't complete.)

2. **Attempts:** How many prompts does it take? Run the task exactly once, count the number of prompts needed until the feature is fully complete and working. Record this number.

3. **Streak:** How many tasks like this could you run back-to-back without failure? For now, record "1" (you're about to test this).

4. **Presence:** How much time did you spend reviewing, correcting, and guiding the agent? Estimate in minutes. This includes reading agent output, providing corrections, and re-prompting.

You now have a baseline. As you implement each force multiplier, you'll see these numbers improve.

---

## Phase 1: Setup and Environment Initialization

Initialize the working codebase and set up your own repository so you have full ownership of the code you'll modify throughout this module.

### Step 1: Clone the Starter Codebase

1. Clone the Module 2 repository and navigate to it:
   ```bash
   git clone https://github.com/CapNexus/agentic-engineering-2.git ae-2
   cd ae-2
   ```

### Step 2: Create Your Own Repository

You'll need your own repository to push changes as you work through the force multipliers.

2. Create a new empty repository on GitHub and point your local clone at it:
   ```bash
   gh repo create ae-2 --private --source . --remote origin --push
   ```
   This creates a private repo under your GitHub account, replaces the remote, and pushes the starter code in one command. (Requires the [GitHub CLI](https://cli.github.com/) — run `gh auth login` first if you haven't already.)

3. Verify the remote is set correctly:
   ```bash
   git remote -v
   ```
   You should see your own repository URL for both fetch and push.

### Step 3: Install Dependencies

5. Install the frontend dependencies:
   ```bash
   cd app/client && npm install && cd ../..
   ```

6. Install the backend dependencies:
   ```bash
   cd app/server && uv sync && cd ../..
   ```

### Step 4: Start the Application

7. Start the application. The start script launches both frontend and backend:
   ```bash
   ./scripts/start.sh
   ```

8. Open the application in your browser at http://localhost:5173.

9. Click "Upload Data" and load the sample datasets — "Users Data" and "Product Inventory" — to populate the database with tables.

10. Try one of the pre-canned queries that appear (e.g., "Show all rows" or "First 10 rows") to verify the system works end-to-end.

### Step 5: Open Kiro CLI and Orient Your Agent

11. In a separate terminal, open Kiro CLI:
    ```bash
    kiro-cli chat
    ```

12. Have your agent explore the codebase. In the Kiro CLI chat, type:
    ```
    "Describe the folder structure of this application.
    What are the main directories?
    How is the codebase organized?"
    ```

Your baseline environment is now ready. The application is running with basic setup but without optimized force multipliers. Keep the terminal running throughout the demonstration.

---

## Directive #2: Adopt Your Agent's Perspective

Before diving into force multipliers, internalize the core principle: **your agent is brilliant but blind**. Every session starts fresh. Your agent has zero context about your application, your patterns, your decisions, or your intent — unless you give it explicitly.

The Core Four (Context, Model, Prompt, Tools) are your tools for closing that gap. When you set these correctly, your agent operates just as you would. The smaller the impact gap, the more autonomy it has.

As you walk through each force multiplier, think like your agent. What would you need to see to complete this task successfully? What context would make you more confident? What tools would make you faster? What feedback would let you know if you succeeded?

This perspective shift is what separates agentic engineers from those still writing prompts in the AI-coding era.

---

## Force Multiplier #1–4: The Core Four (In-Agent)

These live inside the agent configuration. They answer the question: "What can my agent see, understand, and do?"

### Context: What Can Your Agent See?

Your agent inherits whatever context you provide. The prompt "fix the bug" gives zero context. The prompt "Here are the error logs [PASTED], here's the relevant code [PASTED], here's the test that's failing [PASTED]" gives your agent everything it needs to reason.

**Impact on KPIs:**
- **Attempts:** Poor context = more re-prompts to clarify. Good context = one-shot success.
- **Presence:** Without context, you're explaining the problem. With context, the agent solves it.

**Demonstration:**

1. In Kiro CLI, ask the agent to show you how it's configured:
   ```
   "Read .kiro/agents/default.json and explain what context is auto-loaded."
   ```

2. Notice the `resources` field — this is what gets auto-loaded every session. In ae-2, the agent has no `resources` array, meaning the agent starts with zero auto-loaded context. This is intentional — ae-2 is a starting point where YOU build context progressively.

3. Ask the agent to check for steering files:
   ```
   "List the contents of .kiro/steering/ — are there any steering files?"
   ```
   It's empty. In ae-2, steering files are something you create as part of mastering Force Multiplier #1. Later modules (ae-9) show what a fully built-out steering directory looks like with 8 steering files covering core patterns, output styles, and advanced techniques — all referenced via the `resources` array in `default.json`.

4. Create a new agent prompt for the baseline task without good context:
   ```
   "Add a category filter to the product data explorer."
   ```

5. Observe how the agent asks clarifying questions. It lacks context about:
   - Database schema
   - Frontend component patterns
   - Backend route conventions
   - Where tests should go

   Count the follow-up prompts needed if any. Observe and record how many Credits were used and the time to completion.  

6. Now, create a second prompt with rich context:
   ```
   "Read app/server/core/data_models.py, app/server/server.py,
   app/server/core/sql_processor.py, and
   app/server/tests/core/test_sql_processor.py.
   Then add a category filter to the data explorer with
   full backend support, database changes, tests, and frontend integration."
   ```

7. Observe: Same task, vastly different execution. With context, the agent reads the files it needs, understands the patterns, and one-shots. Without it, it thrashes.

**Key insight:** Context is not just information — it's perspective. When you give your agent the same context you'd use, it becomes you.

---

### Model: Which Model is Solving the Problem?

The model is your agent's brain. Stronger models (opus) are more creative and accurate. Lighter models (haiku) are faster and cheaper. Match the model to task complexity.

**Impact on KPIs:**
- **Size:** Stronger models can hold more work in a single prompt.
- **Attempts:** Stronger models one-shot harder tasks.

**Demonstration:**

1. Ask the agent what model it's using:
   ```
   "Read .kiro/agents/default.json. What model is configured?"
   ```

2. Look for the `"model"` field. In ae-2, it's set to `"auto"` — Kiro's intelligent model routing that selects the right model per task.

3. For the category filter task, create a prompt with an explicitly specified model. Ask your agent to select the right model:
   ```
   "For adding a new feature to the data explorer (backend route,
   database schema changes, tests, and documentation),
   what LLM model can we use for each task and Why?"
   ```

4. The agent should recognize: "Database changes + full integration + tests = complexity. Use 'x' "
5. use the /model command to swap models mid chat and select another cheaper model

6. Create the prompt again
   ```
   "Add category filter with full backend, database, tests, and docs."
   ```

7. Compare execution speed and output quality vs. the baseline. But what actually happened? Did the agent go off and do something unexpected?

**Key insight:** The model isn't a binary choice. Different tasks need different models. Use model routing strategically — pay for opus when accuracy matters most, use haiku for exploration and iteration.

---

### Prompt: What is the Agent Being Asked to Do?

Vague prompts produce vague results. "Fix the bug" is vague. "Identify the root cause using the error logs, implement the fix in [file], run tests to verify, update documentation" is a plan.

Prompts are really just plans. Plans are force multiplier #11. But they start here.

**Impact on KPIs:**
- **Size:** Detailed prompts enable larger tasks in one shot.
- **Attempts:** Clear structure prevents back-and-forth clarification.

**Demonstration:**

1. Create two prompts for the category filter task:

   **Vague:**
   ```
   "Add a category filter to the data explorer."
   ```

   **Structured:**
   ```
   "Add a category filter to the data explorer.

   Step 1: Database — add a 'category' column to products table if not present.
   Step 2: Backend — add a pre-canned query that filters by category to the queries endpoint.
   Step 3: Tests — write tests for the new query generation logic.
   Step 4: Frontend — add a category filter dropdown that populates the SQL editor.
   Step 5: Documentation — update the README with the new feature.

   Execute each step, verify tests pass, and confirm the filter works end-to-end."
   ```

2. Run the vague version first. Count attempts needed.

3. Run the structured version. Count attempts needed.

4. Compare. The structured prompt should require fewer attempts and ship more features.

**Key insight:** Prompts encode your engineering process. A well-structured prompt is a plan your agent can follow step-by-step, reducing ambiguity and failures.

---

### Tools: What Can the Agent Actually Do?

Tools are actions: read files, write code, run bash commands, search the web, call APIs. More tools = more autonomy.

**Impact on KPIs:**
- **Size:** With more tools, agents can do more in one shot (e.g., run tests, commit code).
- **Attempts:** Agents can validate their own work immediately instead of waiting for you.

**Demonstration:**

1. Ask the agent to show you its tool configuration:
   ```
   "Read .kiro/agents/default.json and list which tools you have
   and which ones auto-execute without my confirmation."
   ```

2. Look for two key fields — `"tools"` and `"allowedTools"`:
   - `"tools"` lists all 6 available tools: `fs_read`, `fs_write`, `execute_bash`, `grep`, `glob`, `code`
   - `"allowedTools"` lists tools that auto-execute without confirmation: `fs_read`, `grep`, `glob`, `code`
   - Tools NOT in `allowedTools` (like `fs_write` and `execute_bash`) require user confirmation before executing
   - `"toolsSettings"` further refines behavior — e.g., `execute_bash.autoAllowReadonly: true` auto-allows read-only bash commands

3. Run a prompt that leverages multiple tools in sequence:
   ```
   "Implement the category filter. Read the schema to understand
   the data model, make the code changes, run tests immediately
   after each change, and verify the tests pass before moving forward."
   ```

4. Observe the agent using tools autonomously to validate its work in real-time.

5. Compare to a single-tool scenario (e.g., no execute_bash). Without the ability to run tests, the agent would ship code you'd have to manually test.

**Key insight:** Tools are feedback mechanisms. The more tools your agent has, the tighter the feedback loop, and the faster it can self-correct.

---

## Force Multiplier #5: Standard Output

Standard output is how your application talks to your agent. When something breaks, does your agent see detailed logs, or does it have to guess?

This is one of the highest-impact force multipliers. Agents can't fix what they can't see.

**Impact on KPIs:**
- **Attempts:** Poor logging = agent guesses. Good logging = agent sees exactly what failed and fixes it.
- **Presence:** You don't have to dig through logs and explain errors to the agent.

**The Problem:** Your application has an error, but the error only surfaces on the frontend with no trace through the backend. Your agent can't see it. Or: your application prints generic "Error" messages. Your agent can't diagnose the root cause.

**The Solution:** Structured, detailed logging at every failure point.

### Demonstration: Adding Standard Output to CSV Processing

1. The repo includes a malformed CSV at `app/server/tests/assets/invalid.csv` — it has mismatched column counts across rows. In the application UI, click "Upload Data", then "Browse Files", and upload this file. Observe the error: "Error converting CSV to SQLite."

2. The error is too generic. Your agent can't see what went wrong.

3. In Kiro CLI, ask the agent to review the CSV processor and add logging:
   ```
   "Read app/server/core/file_processor.py. The function has minimal logging.
   Add structured logging to every step:

   - At entry: log the filename, file size, incoming data shape
   - Before parsing: log the encoding being used
   - At each row: log which row is being processed
   - At each error: log the exact cell, row, column, and error message
   - At exit: log success or failure with summary

   Use Python logging module with clear labels (e.g., '[CSV_PROCESSOR]').
   Make the output detailed enough that an agent can trace exactly what went wrong."
   ```

4. Approve the agent's file changes when prompted.

5. Go back to the application. Upload `app/server/tests/assets/invalid.csv` again.

6. Watch the server terminal. Now it shows detailed output like:
   ```
   [CSV_PROCESSOR] Processing file: invalid.csv (size: 56B)
   [CSV_PROCESSOR] Detected 3 columns: ['Name', 'Age', 'City']
   [CSV_PROCESSOR] Row 1: 2 values — expected 3 (missing: City)
   [CSV_PROCESSOR] Row 2: 4 values — expected 3 (extra column)
   [CSV_PROCESSOR] Row 3: empty value in column 'Age'
   [CSV_PROCESSOR] Failed: column count mismatch across rows
   ```

7. Now copy this entire log output and paste it into a new Kiro CLI prompt:
   ```
   "Here's the server log from the failed CSV import:
   [PASTE FULL LOG]

   What's the root cause? How should we fix it?"
   ```

8. The agent, armed with detailed output, immediately identifies: "Rows have inconsistent column counts — row 1 is missing a value, row 2 has an extra field. We need to handle ragged CSVs gracefully."

9. The agent can now propose a fix with high confidence.

**Key insight:** Standard output is your agent's eyes. Without it, your agent is operating blind. With it, your agent becomes a debugger — it can trace failures and fix them autonomously.

---

## Force Multiplier #6: Types

Strongly-typed code is dramatically easier for agents to understand and modify than dynamically-typed code. Types are executable documentation.

**Impact on KPIs:**
- **Attempts:** Clear types mean the agent knows exactly what data should look like. No guessing.
- **Size:** With types, agents can modify code confidently without breaking other parts.

### Demonstration: Creating Type Definitions

1. In Kiro CLI, ask the agent to review the current data flow:
   ```
   "Read app/server/core/data_models.py and app/server/core/sql_processor.py.
   What types are defined? Where are types missing or incomplete?"
   ```

2. ae-2 already has `data_models.py` — review how it defines data structures. Notice where the sql_processor function accepts input and returns output. If types are missing or incomplete, the agent has to infer the structure from the code.

3. Ask the agent to create explicit type definitions:
   ```
   "Create explicit type definitions for our query system.

   Create two types:
   1. QueryRequest — what comes from the frontend:
      - sql: string (the SQL query to execute)

   2. QueryResponse — what we return:
      - success: bool
      - sql: string (the executed SQL)
      - results: list of dicts (actual query results)
      - error: string (if success=false)
      - execution_time_ms: float (in milliseconds)

   Create these as Pydantic BaseModel classes in app/server/core/data_models.py."
   ```

4. Approve the agent's file changes when prompted.  (if you trusted all tools previous this approval request may note happen)

5. Review the created types. They should look like:
   ```python
   from pydantic import BaseModel
   from typing import List, Dict, Any, Optional

   class QueryRequest(BaseModel):
       sql: str

   class QueryResponse(BaseModel):
       sql: str
       results: List[Dict[str, Any]]
       columns: List[str]
       row_count: int
       execution_time_ms: float
       error: Optional[str] = None
   ```

6. Now, create a new prompt to use these types:
   ```
   "Update the query route to use QueryRequest and QueryResponse types.
   Replace any loose dictionaries with these formal types.
   This will make it clear to future agents (and your team)
   exactly what data flows through the system."
   ```

7. The agent, now armed with type definitions, can modify the code with confidence. It knows:
   - What the frontend will send
   - What the backend should return
   - What properties are required vs. optional

**Key insight:** Types remove ambiguity. When your agent sees a type definition, it doesn't have to guess. It knows exactly what shape the data should have, and it can spot errors immediately.

---

## Force Multiplier #7: Architecture

Is your codebase modular or monolithic? Can your agent understand one module in isolation, or does it need the entire system?

Consistency and separation matter most. If adding a new API route always follows the same pattern, your agent learns once and applies it everywhere.

**Impact on KPIs:**
- **Size:** Agents can work on individual modules without breaking the whole system.
- **Attempts:** Consistent patterns mean agents know where to look and what to do.

### Demonstration: Examining and Reinforcing Architecture

1. Ask the agent to explore the directory structure:
   ```
   "Show me the file structure under app/server/ and explain
   how the backend is organized."
   ```

2. Point out the architecture:
   - `server.py` — FastAPI app with API routes
   - `core/` — business logic (data models, file processing, SQL execution, insights)
   - `tests/` — test files mirroring the `core/` structure

3. Explain this architecture to your agent:
   ```
   "Our codebase follows this pattern:
   - New feature logic goes in core/
   - HTTP endpoints are defined in server.py
   - Tests in tests/core/ mirror the core/ structure
   - Data models live in core/data_models.py
   - TypeScript types in client/src/types.d.ts mirror the Pydantic models

   When I ask you to add a feature,
   follow this pattern consistently."
   ```

4. Now, create the baseline task again with this architectural context:
   ```
   "Add category filter to the data explorer.

   Following our architecture:
   - Add the query logic to core/sql_processor.py
   - Add the route to server.py
   - Add tests in tests/core/test_sql_processor.py
   - Update data models in core/data_models.py
   - Document in the README

   Where would each piece go?"
   ```

5. The agent, understanding the architecture, immediately proposes:
   - `core/sql_processor.py` — add query filtering logic
   - `server.py` — add new route handler
   - `tests/core/test_sql_processor.py` — add tests for the query
   - `core/data_models.py` — add request/response models
   - Update README with the new endpoint

6. The consistency of the architecture cuts the agent's decision-making in half. It's not inventing structure — it's following a known pattern.

**Key insight:** Consistent architecture is a guide for your agent. The more predictable your codebase structure, the fewer decisions the agent has to make, and the faster it executes.

---

## Force Multiplier #8: Documentation

READMEs, architectural decision records, inline comments, and API docs. These communicate to your agent *why* something was built, not just *how*.

Agents that understand the "why" make better decisions when modifying code.

**Impact on KPIs:**
- **Attempts:** Agents understand intent and avoid breaking assumptions.
- **Size:** Agents can work on larger pieces because they understand context.

### Demonstration: Leveraging Documentation

1. Ask the agent to read the project documentation:
   ```
   "Read README.md and specs/sql_data_explorer.md.
   Summarize what this project does and what design decisions were made."
   ```

2. Create a prompt that references this documentation:
   ```
   "I'm adding category filtering to the data explorer.
   Before you start, read the README and the spec document.

   What are the constraints or assumptions I should know about?
   What decisions have we made before that I need to respect?"
   ```

3. The agent, informed by documentation, avoids pitfalls and aligns with previous decisions.

**Key insight:** Documentation is not overhead — it's force multiplier infrastructure. When your agent understands the "why," it operates with context, not just instructions.

---

## Force Multiplier #9: Commands and Scripts

Commands are reusable prompts. Scripts are reusable code. Together, they give your agent a library of actions.

Instead of telling the agent everything every time, you can say "run the setup command" and it executes a stored sequence.

**Impact on KPIs:**
- **Size:** Agents can execute complex sequences with a single trigger.
- **Presence:** You don't have to explain the same setup steps every session.

### Demonstration: Using Commands and Scripts

1. Ask the agent to review the available scripts:
   ```
   "Read scripts/start.sh and scripts/stop_apps.sh.
   What does each one do?"
   ```

2. Then ask:
   ```
   "What scripts are available in the scripts/ directory?
   What does each one do?
   If I wanted to completely reset the application
   (clear database, stop services, restart fresh),
   what sequence of commands would you run?"
   ```

3. The agent reviews the scripts and proposes the sequence:
   ```
   ./scripts/stop_apps.sh
   rm -f app/server/db/database.db
   ./scripts/start.sh
   ```

4. Ask the agent to create a new template file:
   ```
   ---
   name: Reset Application
   description: Stop all services, clear database, and restart fresh
   tags: [maintenance, setup]
   ---

   # Reset Application

   Run this workflow to completely reset the development environment:

   1. Stop all running services
   2. Clear the database
   3. Start the application
   ```

   ae-2 already has three templates in `.kiro/templates/`: `install.md`, `prime.md`, and `tools.md`. These are reusable prompt files that encode common workflows.

6. Now, instead of explaining the reset process every time, you can say: "run the reset command" and the agent executes it.

**Key insight:** Commands and scripts are leverage. They encode your workflows so the agent doesn't have to reinvent them every session.

---

## Force Multiplier #10: Tests

Tests are automated feedback loops. If your agent can run tests and see pass/fail, it can reason about whether its changes work.

Without tests, agents operate blind — they say the work is done, you run the application, you see bugs.

**Impact on KPIs:**
- **Attempts:** Agents run tests immediately and fix failures before returning.
- **Size:** Agents can ship multiple features confidently because tests validate each one.
- **Streak:** Agents one-shot more reliably when tests catch issues immediately.

### Demonstration: Running and Leveraging Tests

1. Ask the agent to explore the test structure:
   ```
   "Show me the test files under app/server/tests/ and read
   app/server/tests/core/test_sql_processor.py.
   How are the tests organized?"
   ```

2. Notice: tests in `tests/core/` mirror the `core/` structure. There's a test file for each core module (`test_file_processor.py`, `test_sql_processor.py`).

3. Create a prompt for the category filter feature with explicit testing requirements:
   ```
   "Add category filter to the data explorer.

   After implementation:
   1. Write tests for the new category filter logic
   2. Run the full test suite: cd app/server && uv run --extra dev pytest
   3. Show me the test results
   4. Fix any failures
   5. Re-run tests until all pass

   Don't return until tests pass."
   ```

4. The agent runs tests autonomously and sees failures in real-time:
   ```
   FAILED test_sql_processor.py::test_filter_by_category - AssertionError: ...
   ```

5. The agent fixes the code, runs tests again, and iterates until all pass.

6. You never see broken code because the agent validated it against tests before shipping.

**Key insight:** Tests are the agent's quality gate. The more comprehensive your tests, the more confidently your agent can ship.

---

## Force Multiplier #11: Plans

Plans are detailed prompts that carry more information. They're structured, step-by-step specifications of what the agent should do.

Plans enable one-shot success. Instead of back-and-forth iteration, a detailed plan lets the agent ship entire features in a single prompt.

**Impact on KPIs:**
- **Attempts:** Detailed plans enable one-shot completion.
- **Size:** Plans can coordinate multiple tasks (backend + tests + docs) in one shot.

### Demonstration: Creating and Using Plans

1. Ask the agent to review existing plan files:
   ```
   "Read specs/sql_data_explorer.md and summarize its structure.
   What sections does it include? How detailed is it?"
   ```

2. Notice: specs contain far more detail than a typical prompt. They include:
   - High-level overview
   - Exact code examples
   - Database schema changes
   - API contract
   - Test cases
   - Documentation requirements

3. Create a detailed plan for the category filter feature. Ask your agent:
   ```
   "Create a detailed specification for adding category filtering to the data explorer.

   Include:
   - Database schema changes (exact SQL)
   - Backend API contract (exact route, request/response format)
   - Pre-canned query additions
   - Frontend component requirements (what UI elements to add)
   - Test cases (happy path, edge cases)
   - Documentation updates

   Make this so detailed that another agent could implement it without asking questions."
   ```

4. The agent will write the spec to `specs/category_filter_spec.md`. Approve the file creation when prompted.

5. Now, use that plan in a new prompt:
   ```
   "Read specs/category_filter_spec.md completely.
   Then implement it exactly.
   Don't ask questions.
   Follow the spec."
   ```

6. The agent, given a detailed plan, executes it in one shot.

**Key insight:** Plans are force multiplier for prompts. They carry more information, enabling larger tasks in fewer attempts.

---

## Force Multiplier #12: Agentic Development Workflows (ADWs)

ADWs are the highest level of abstraction. They break complex work into smaller agent roles: planner, coder, tester, reviewer. One command kicks off a fully autonomous pipeline.

**Impact on KPIs:**
- **Size:** ADWs coordinate multiple agents to ship large features.
- **Attempts:** Broken down into smaller, focused agents, fewer failures.
- **Presence:** Zero — you trigger the workflow and it runs end-to-end.

### Demonstration: Designing an ADW

ADWs in Kiro CLI combine:
- Multiple templates for different workflow stages (planning, coding, testing, documentation)
- Hook scripts for observability and orchestration (introduced in later modules)
- Sub-agents for specialized roles (multiple agent JSON files)

1. Ask the agent to review its own configuration and the existing templates:
   ```
   "Read .kiro/agents/default.json and all files in .kiro/templates/.
   What tools are configured? What templates already exist and what does each one do?"
   ```

   ae-2's `default.json` configures tools, allowedTools, and toolsSettings — the execution layer for any ADW. The three templates (`prime.md`, `install.md`, `tools.md`) encode reusable workflows. Templates are the building blocks of ADWs — each template becomes a phase in a larger workflow. ae-2 establishes the tool foundation; hooks and multi-agent orchestration are added in later modules.

2. Conceptually, an ADW breaks a feature into phases — each phase is a template the agent executes in sequence:

   - **PLAN** — Read the requirements, create a detailed spec
   - **CODE** — Implement the spec exactly
   - **TEST** — Run tests, fix failures
   - **DOCUMENT** — Update README and API docs
   - **REVIEW** — Verify end-to-end functionality

   Each phase is a prompt or sub-agent. Hooks can trigger the next phase automatically. One command triggers the entire workflow.

3. Ask the agent to create template files for each phase:
   ```
   "Create four template files in .kiro/templates/:
   - feature_plan.md — planning phase template
   - feature_code.md — coding phase template
   - feature_test.md — testing phase template
   - feature_workflow.md — master workflow that chains all phases

   Follow the same frontmatter format as the existing templates."
   ```

4. Approve the file creations when prompted.

5. Now, instead of manually running five prompts, you can invoke the workflow template and the agent executes the entire pipeline.

6. The workflow executes end-to-end: plan → code → test → document → review. In later modules, you'll see this pattern fully realized with specialized agents and hook-based orchestration.

**Key insight:** ADWs are eventually meant to be fully autonomous pipelines. When you set them up, your codebase literally runs itself. You trigger a workflow and check back when it's done.

---

## Phase 11: Measuring KPI Improvement

Now that you've implemented all 12 force multipliers, measure the impact.

### Step 1: Re-Run the Baseline Task

Run the category filter task again with all force multipliers in place:
```
"Add a new feature to the data explorer that filters products by category
with full backend support, database integration, tests, and documentation."
```

### Step 2: Measure New KPIs

Record the new metrics:

1. **Size:** How many features completed in a single prompt? Compare to baseline. (Example: With all force multipliers, entire feature ships in one prompt.)

2. **Attempts:** How many prompts needed? Compare to baseline. (Example: Baseline was 5 attempts, now it's 1.)

3. **Streak:** Run the task three more times. How many consecutive one-shot successes? (Example: 4 consecutive one-shot features.)

4. **Presence:** How much time did you spend intervening? Compare to baseline. (Example: Baseline was 45 minutes, now it's 5 minutes of setup only.)

### Step 3: Diagnostic Map — Which Force Multiplier Fixed Which KPI?

Create a table showing the impact:

| KPI | Baseline | Final | Force Multipliers That Helped |
|-----|----------|-------|-------------------------------|
| Size | 1 component/prompt | 4 components/prompt | Context, Prompt (Plan), Commands/Scripts, ADWs |
| Attempts | 5 prompts | 1 prompt | All of them, but especially Types, Tests, Documentation, Plan |
| Streak | 1 success | 4 consecutive | Tests, Standard Output, Architecture |
| Presence | 45 minutes | 5 minutes | All force multipliers together |

### Step 4: The Diagnostic Troubleshooting Table

Use this table to identify which force multiplier to improve when you encounter problems:

| Problem | Root Cause | Force Multiplier to Improve |
|---------|-----------|----------------------------|
| Agent asks clarifying questions | Missing context | #1 Context: load steering files with codebase overview |
| Agent completes task but with bugs | Can't validate work | #10 Tests: add comprehensive test coverage |
| Agent gets confused about where code goes | Inconsistent architecture | #7 Architecture: establish consistent patterns |
| Agent doesn't understand data structure | Weak typing | #6 Types: add Pydantic models, type hints |
| Agent gets lost in large prompt | Task too big for one attempt | #11 Plan: create detailed specs before coding |
| Agent complains "not enough information" | Poor documentation | #8 Documentation: add READMEs and API docs |
| Errors happen, agent can't see them | Missing logging | #5 Standard Output: add structured logging |
| Same setup every session | No command/script library | #9 Commands/Scripts: create reusable workflows |
| Still managing multiple prompts manually | No automation | #12 ADWs: create autonomous workflows |

---

## The Tool-Agnostic Truth

There is nothing tool-specific about these force multipliers. Every agentic coding tool — Claude Code, Kiro, Cline, or future tools — uses the same underlying approach:

- Context, Model, Prompt, Tools (the Core Four) work everywhere
- Standard Output, Types, Architecture, Documentation, Commands/Scripts, Tests, Plans apply to every codebase
- ADWs scale across any platform that supports sub-agents

These force multipliers stay in your codebase regardless of the agent, tool, model, or framework you use. That's what makes them fundamental. That's what makes them worth investing in.

---

## Success Criteria

You've successfully completed this module when you can:

- Explain all 12 force multipliers and how each impacts KPIs
- Measure baseline KPIs for a task before optimization
- Implement each force multiplier hands-on in your codebase
- Re-run the same task and measure KPI improvement
- Use the diagnostic map to identify which force multiplier to improve for your specific problems
- Understand that these principles transfer across tools
- Measure Presence, Size, Attempts, and Streak consistently (never Speed)
- Recognize that in-codebase force multipliers (#5–12) have the highest ROI

---

## Key Artifacts Created During This Runbook

- **Baseline KPI measurements** (recorded before optimization)
- **Improved logging** in CSV processor (Standard Output)
- **Type definitions** (QueryRequest, QueryResponse)
- **Architectural guide** for agent navigation
- **Specification document** (category filter feature)
- **Test coverage** validating feature behavior
- **Prompt library** and reusable commands
- **ADW components** for autonomous workflows
- **Final KPI measurements** showing improvement

---

## Next Module: Success is Planned

Module 03 focuses on Force Multiplier #11 in depth: **Plans**. You'll learn meta-prompting — how to create such detailed specifications that your agent one-shots entire features reliably. You'll learn to write plans from your agent's perspective, increasing the quality of what your codebase ships.

Before proceeding to Module 03, revisit one of your force multipliers and improve it further. The journey toward zero impact gap continues.
