# TaskForge

TaskForge is a lightweight job queue service for local workflows: enqueue jobs over HTTP or CLI, then run a background worker to process them.

## Quickstart ✅

These steps get you a local copy running quickly. All examples assume a POSIX shell; where different, a Windows equivalent is shown.

### 1) Prerequisites

- **Python 3.10 or newer**
- Optional: **Poetry** (recommended for dependency management) or a working `pip`/`venv` setup

### 2) Install

With Poetry (recommended):

```bash
poetry install
# If you want development tools (tests, httpx, etc):
poetry install --with dev
```

With a virtualenv + pip:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
# .\.venv\Scripts\Activate.ps1
# Windows (cmd)
# .\.venv\Scripts\activate.bat
pip install -e .
# To install dev/test extras:
pip install -e '.[dev]'
```

### 3) Configure

TaskForge uses SQLite by default. The database path and worker polling interval are controlled by environment variables:

- `TASKFORGE_DB_PATH` (default: `./taskforge.db`)
- `TASKFORGE_POLL_INTERVAL_S` (default: `0.25`)

Set the DB path (examples):

- POSIX (bash / zsh):

```bash
export TASKFORGE_DB_PATH=./taskforge.db
```

- Windows (cmd):

```cmd
set TASKFORGE_DB_PATH=.\taskforge.db
```

- Windows (PowerShell):

```powershell
$env:TASKFORGE_DB_PATH = '.\taskforge.db'
```

> Note: There is no external database service required for the default setup—TaskForge uses a local SQLite file. (There is currently no built-in Postgres integration.)

### 4) Initialize the database

Create the schema (this creates the SQLite file if it does not exist):

```bash
taskforge init-db
```

### 5) Run the API server

You can run the HTTP API with the included CLI:

```bash
taskforge serve --host 127.0.0.1 --port 8080
```

Or run directly with Uvicorn (same app):

```bash
uvicorn taskforge.api:app --reload --port 8000
```

### 6) Run the worker

In another terminal (worker polls the DB for queued jobs):

```bash
taskforge run-worker
```

Optionally set the poll interval (seconds) with `TASKFORGE_POLL_INTERVAL_S`.

### 7) Enqueue a job

HTTP (curl):

```bash
curl -X POST http://localhost:8080/jobs \
  -H 'content-type: application/json' \
  -d '{"kind":"uppercase","payload":{"text":"hello"}}'
```

CLI:

```bash
taskforge enqueue uppercase --payload '{"text":"hello"}'
```

### CLI reference

Top-level subcommands provided by `taskforge`:

- `init-db` — create the SQLite schema
- `serve [--host] [--port]` — run the HTTP API
- `run-worker` — run the background worker loop
- `enqueue <kind> [--payload]` — enqueue a job (kinds: `uppercase`, `reverse`)

---

## Development 🔧

- Run tests (pytest is a dev dependency):

```bash
# If using poetry dev extras
poetry run pytest
# Or with virtualenv
python -m pytest
```

- Recommended tools (optional): `black`, `ruff` (install with `pip install black ruff` if you plan to run them locally).

- Project layout: `src/taskforge/*`

## Docs

- Setup details: `SETUP.md`
- Contributing: `CONTRIBUTING.md`

