# Setup

This doc describes how to set up TaskForge for local development.

## Prerequisites

- Python 3.10 or later
- Git

## Install

### 1. Clone the repository and create a virtual environment

```bash
git clone <repository-url>
cd taskforge
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

**On Linux/macOS:**
```bash
source .venv/bin/activate
```

**On Windows (Command Prompt):**
```bash
.venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

Install the project in development mode (includes test dependencies):

```bash
pip install -e ".[dev]"
```

This installs:
- FastAPI, Pydantic, Uvicorn (runtime)
- pytest, httpx (testing)

## Database

TaskForge uses SQLite by default, which requires no external setup. The database file is created automatically when you run the project.

**Optional:** To use a different database location, set the environment variable:

```bash
export TASKFORGE_DB_PATH=/path/to/database.db
```

The default location is `./taskforge.db` in the project root.

## Run locally

### Start the worker first

The worker processes background jobs:

```bash
taskforge run-worker
```

You should see output indicating it's polling for jobs (every 0.25 seconds by default).

### Start the API server

In another terminal, start the HTTP API:

```bash
taskforge serve --port 8000
```

The API will be available at `http://localhost:8000`.

Check health:
```bash
curl http://localhost:8000/health
```

## Environment variables

Optional configuration for development:

- `TASKFORGE_DB_PATH` (default: `./taskforge.db`)
  - Path to the SQLite database file
  - Example: `TASKFORGE_DB_PATH=/tmp/taskforge.db`

- `TASKFORGE_POLL_INTERVAL_S` (default: `0.25`)
  - How often the worker checks for new jobs (in seconds)
  - Example: `TASKFORGE_POLL_INTERVAL_S=1`

## Running tests

```bash
pytest
```

All tests should pass. Tests use a temporary database and don't require external services.
