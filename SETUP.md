# Setup

This doc describes how to set up TaskForge for local development.

## Prerequisites

- Python
- Docker (for the local database)

## Install

Create a virtualenv and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Database

Start Postgres:

```bash
docker compose up -d db
```

Then run migrations:

```bash
taskforge init
```

## Run locally

Start the worker first:

```bash
taskforge run-worker
```

Then start the API server:

```bash
uvicorn taskforge.api:app --reload --port 8000
```

## Environment variables

- `TASKFORGE_DB`
- `TASKFORGE_POLL_INTERVAL`
