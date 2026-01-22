# TaskForge

TaskForge is a lightweight job queue service for local workflows: enqueue jobs over HTTP or CLI, then run a worker to process them.

## Prerequisites

- Python 3.10 or higher
- pip

## Quickstart

### 1) Install

Install TaskForge in development mode:

```bash
pip install -e .
```

### 2) Initialize Database

Create the SQLite database and schema:

```bash
taskforge init-db
```

### 3) Run API Server

Start the HTTP API (default port 8000):

```bash
taskforge serve
```

Or specify a custom port:

```bash
taskforge serve --port 8080
```

### 4) Run Worker

In another terminal, start the background worker:

```bash
taskforge run-worker
```

### 5) Enqueue a Job

Submit a job via the HTTP API:

```bash
curl -X POST http://localhost:8000/jobs \
  -H 'content-type: application/json' \
  -d '{"kind":"uppercase","payload":{"text":"hello"}}'
```

Or use the CLI:

```bash
taskforge enqueue uppercase --payload '{"text":"hello"}'
```

## Configuration

Optional environment variables:

- `TASKFORGE_DB_PATH` - Database file path (default: `./taskforge.db`)
- `TASKFORGE_POLL_INTERVAL_S` - Worker poll interval in seconds (default: `0.25`)

Example:

```bash
export TASKFORGE_DB_PATH=./my-queue.db
export TASKFORGE_POLL_INTERVAL_S=1.0
```

## Development

- Install dev dependencies:

```bash
pip install -e ".[dev]"
```

- Run tests:

```bash
pytest
```

- Project layout: `src/taskforge/*`

## Docs

- Setup details: `SETUP.md`
- Contributing: `CONTRIBUTING.md`
