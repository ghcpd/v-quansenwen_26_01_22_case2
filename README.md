# TaskForge

TaskForge is a lightweight job queue service for local workflows: enqueue jobs over HTTP or CLI, then run a worker to process them.

## Quickstart

### 1) Install

Install Python 3.10+ and set up a virtual environment, then install the project in development mode:

```bash
python -m venv .venv

# On Linux/macOS:
source .venv/bin/activate

# On Windows (Command Prompt):
.venv\Scripts\activate

# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
```

Then install the project with development dependencies:

```bash
pip install -e ".[dev]"
```

### 2) Initialize database

Create the SQLite database schema:

```bash
taskforge init-db
```

### 3) Run worker

In one terminal, start the background worker (processes jobs):

```bash
taskforge run-worker
```

### 4) Run API

In another terminal, start the HTTP API server:

```bash
taskforge serve --port 8080
```

### 5) Enqueue a job

In a third terminal, post a job to the API:

```bash
curl -X POST http://localhost:8080/jobs \
  -H 'content-type: application/json' \
  -d '{"kind":"uppercase","payload":{"text":"hello"}}'
```

## Development

- Run tests:

```bash
pytest
```

- Project layout: `src/taskforge/*`

## Docs

- Setup details: `SETUP.md`
- Contributing: `CONTRIBUTING.md`
