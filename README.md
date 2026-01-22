# TaskForge

TaskForge is a lightweight job queue service for local workflows: enqueue jobs over HTTP or CLI, then run a worker to process them.

## Quickstart

### Prerequisites

- Python >= 3.10

### 1) Install

Install dependencies and the package in editable mode:

```bash
pip install -e .
```

### 2) Configure

Set the database path (optional, defaults to `./taskforge.db`):

```bash
export TASKFORGE_DB_PATH=./taskforge.db
```

### 3) Initialize Database

```bash
taskforge init-db
```

### 4) Run API

```bash
taskforge serve --port 8000
```

### 5) Run worker

In another terminal:

```bash
taskforge run-worker
```

### 6) Enqueue

```bash
taskforge enqueue uppercase --payload '{"text":"hello"}'
```

Or via HTTP:

```bash
curl -X POST http://localhost:8000/jobs \
  -H 'content-type: application/json' \
  -d '{"kind":"uppercase","payload":{"text":"hello"}}'
```

## Development

- Run tests:

```bash
pip install -e .[dev]
pytest
```

- Project layout: `src/taskforge/*`

## Docs

- Setup details: `SETUP.md`
- Contributing: `CONTRIBUTING.md`
