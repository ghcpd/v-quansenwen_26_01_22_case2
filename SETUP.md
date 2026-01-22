# Setup

This doc describes how to set up TaskForge for local development.

## Prerequisites

- Python >= 3.10

## Install

Install dependencies and the package in editable mode:

```bash
pip install -e .
```

For development dependencies:

```bash
pip install -e .[dev]
```

## Database

TaskForge uses SQLite for local development. Initialize the database:

```bash
taskforge init-db
```

The database file will be created at `./taskforge.db` by default. You can customize the path with the `TASKFORGE_DB_PATH` environment variable.

## Run locally

Start the worker first:

```bash
taskforge run-worker
```

Then start the API server in another terminal:

```bash
taskforge serve --port 8000
```

## Environment variables

- `TASKFORGE_DB_PATH`: Path to the SQLite database file (default: `./taskforge.db`)
- `TASKFORGE_POLL_INTERVAL_S`: Polling interval for the worker in seconds (default: `0.25`)
