from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

from . import db


@dataclass(frozen=True)
class WorkResult:
    ok: bool
    result: dict[str, Any]


def process(kind: str, payload: dict[str, Any]) -> WorkResult:
    if kind == "uppercase":
        text = str(payload.get("text", ""))
        return WorkResult(ok=True, result={"text": text.upper()})

    if kind == "reverse":
        text = str(payload.get("text", ""))
        return WorkResult(ok=True, result={"text": text[::-1]})

    return WorkResult(ok=False, result={"error": f"unknown job kind: {kind}"})


def run_worker_loop(conn, *, poll_interval_s: float) -> None:
    while True:
        job = db.claim_next_job(conn)
        if job is None:
            time.sleep(poll_interval_s)
            continue

        try:
            outcome = process(job.kind, job.payload)
            if outcome.ok:
                db.complete_job(conn, job.id, result=outcome.result)
            else:
                db.fail_job(conn, job.id, error=str(outcome.result.get("error", "failed")))
        except Exception as e:  # pragma: no cover
            db.fail_job(conn, job.id, error=f"exception: {e}")
