# TaskForge

TaskForge is a lightweight job queue service for local workflows: enqueue jobs over HTTP or CLI, then run a worker to process them.

## Quickstart

### 1) Install

We recommend Poetry:

```bash
poetry install
```

### 2) Configure

Set the database URL:

```bash
export TASKFORGE_DATABASE_URL=sqlite:///./taskforge.db
```

### 3) Run API

```bash
taskforge serve --port 8080
```

### 4) Run worker

In another terminal:

```bash
taskforge worker
```

### 5) Enqueue

```bash
curl -X POST http://localhost:8080/jobs \
  -H 'content-type: application/json' \
  -d '{"kind":"uppercase","payload":{"text":"hello"}}'
```

## Development

- Run tests:

```bash
python -m unittest
```

- Project layout: `src/taskforge/*`

## Docs

- Setup details: `SETUP.md`
- Contributing: `CONTRIBUTING.md`
