# Setup

This doc describes how to set up TaskForge for local development.

## Prerequisites

- Python 3.10 or higher
- pip

## Install

### Option 1: Virtual Environment (Recommended)

Create a virtual environment and install:

**On macOS/Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

**On Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -e ".[dev]"
```

**On Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

### Option 2: Direct Install

Install directly into your Python environment:

```bash
pip install -e ".[dev]"
```

## Database

TaskForge uses SQLite (no Docker required). Initialize the database schema:

```bash
taskforge init-db
```

This creates a `taskforge.db` file in your current directory.

## Run Locally

### Method 1: Using CLI Commands (Recommended)

Start the worker in one terminal:

```bash
taskforge run-worker
```

Start the API server in another terminal:

```bash
taskforge serve
```

The API will be available at `http://localhost:8000` by default.

### Method 2: Using Uvicorn Directly

For development with auto-reload:

```bash
uvicorn taskforge.api:app --reload --port 8000
```

## Environment Variables

Optional configuration:

- `TASKFORGE_DB_PATH` - Path to the SQLite database file (default: `./taskforge.db`)
- `TASKFORGE_POLL_INTERVAL_S` - Worker polling interval in seconds (default: `0.25`)

## Troubleshooting

### Database not found

Make sure you've run `taskforge init-db` at least once. The database file is created automatically when commands run, but the schema must be initialized.

### Port already in use

If port 8000 is already taken, specify a different port:

```bash
taskforge serve --port 8080
```

### Module not found errors

Ensure you've installed the package in development mode:

```bash
pip install -e .
```
