from __future__ import annotations

from pathlib import Path

from taskforge import db
from taskforge.worker import process


def test_worker_process() -> None:
    assert process("uppercase", {"text": "hi"}).result["text"] == "HI"
    assert process("reverse", {"text": "abc"}).result["text"] == "cba"


def test_db_roundtrip(tmp_path: Path) -> None:
    conn = db.connect(tmp_path / "t.db")
    db.init_db(conn)
    job_id = db.enqueue(conn, kind="uppercase", payload={"text": "hello"})
    job = db.fetch_job(conn, job_id)
    assert job is not None
    assert job.status == "queued"
