from __future__ import annotations

import json
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  kind TEXT NOT NULL,
  payload_json TEXT NOT NULL,
  status TEXT NOT NULL,
  result_json TEXT,
  created_at REAL NOT NULL,
  updated_at REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_jobs_status_created ON jobs(status, created_at);
"""


@dataclass(frozen=True)
class Job:
    id: int
    kind: str
    payload: dict[str, Any]
    status: str
    result: Optional[dict[str, Any]]
    created_at: float
    updated_at: float


def connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA_SQL)
    conn.commit()


def enqueue(conn: sqlite3.Connection, *, kind: str, payload: dict[str, Any]) -> int:
    now = time.time()
    cur = conn.execute(
        "INSERT INTO jobs(kind, payload_json, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
        (kind, json.dumps(payload), "queued", now, now),
    )
    conn.commit()
    return int(cur.lastrowid)


def fetch_job(conn: sqlite3.Connection, job_id: int) -> Optional[Job]:
    row = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if row is None:
        return None
    return _row_to_job(row)


def claim_next_job(conn: sqlite3.Connection) -> Optional[Job]:
    # Simple single-worker-friendly claim.
    row = conn.execute(
        "SELECT * FROM jobs WHERE status = 'queued' ORDER BY created_at ASC LIMIT 1"
    ).fetchone()
    if row is None:
        return None

    job_id = int(row["id"])
    now = time.time()
    conn.execute(
        "UPDATE jobs SET status = 'in_progress', updated_at = ? WHERE id = ? AND status = 'queued'",
        (now, job_id),
    )
    conn.commit()

    row2 = conn.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if row2 is None:
        return None
    if row2["status"] != "in_progress":
        return None
    return _row_to_job(row2)


def complete_job(conn: sqlite3.Connection, job_id: int, *, result: dict[str, Any]) -> None:
    now = time.time()
    conn.execute(
        "UPDATE jobs SET status = 'done', result_json = ?, updated_at = ? WHERE id = ?",
        (json.dumps(result), now, job_id),
    )
    conn.commit()


def fail_job(conn: sqlite3.Connection, job_id: int, *, error: str) -> None:
    now = time.time()
    conn.execute(
        "UPDATE jobs SET status = 'failed', result_json = ?, updated_at = ? WHERE id = ?",
        (json.dumps({"error": error}), now, job_id),
    )
    conn.commit()


def _row_to_job(row: sqlite3.Row) -> Job:
    payload = json.loads(row["payload_json"]) if row["payload_json"] else {}
    result = json.loads(row["result_json"]) if row["result_json"] else None
    return Job(
        id=int(row["id"]),
        kind=str(row["kind"]),
        payload=payload,
        status=str(row["status"]),
        result=result,
        created_at=float(row["created_at"]),
        updated_at=float(row["updated_at"]),
    )
