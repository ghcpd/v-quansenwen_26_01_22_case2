# Setup

This document explains how to set up TaskForge for local development and clarifies environment-specific details.

## Prerequisites

- **Python 3.10 or newer**
- Optional: **Poetry** for dependency management, or a `venv` + `pip` workflow

> Note: The project uses SQLite by default and does not require Docker or an external database for local development.

## Install

With Poetry (recommended):

```bash
poetry install
# Include development extras for running tests:
poetry install --with dev
```

With virtualenv + pip:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
# .\.venv\Scripts\Activate.ps1
pip install -e .
# To install optional development/test extras
pip install -e '.[dev]'
```

## Database (SQLite)

TaskForge uses a local SQLite file by default. Initialize the schema with:

```bash
taskforge init-db
```

The default path is `./taskforge.db`. To change it, set the `TASKFORGE_DB_PATH` environment variable before running commands.

## Run locally

1. (Optional) Set `TASKFORGE_DB_PATH` or `TASKFORGE_POLL_INTERVAL_S` if you want non-default values.

2. Initialize the DB (once):

```bash
taskforge init-db
```

3. Start the worker (it will poll the DB for queued jobs):

```bash
taskforge run-worker
```

4. In another terminal, start the API server:

```bash
taskforge serve --port 8000
```

## Environment variables

- `TASKFORGE_DB_PATH` — path to the SQLite file (default `./taskforge.db`)
- `TASKFORGE_POLL_INTERVAL_S` — how often the worker polls for new jobs in seconds (default `0.25`)

## Notes

- The project does **not** currently provide a Postgres backend out of the box. If you need a remote DB, you'll need to manage that integration separately.

