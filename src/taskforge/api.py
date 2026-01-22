from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from . import db
from .config import get_settings


class EnqueueRequest(BaseModel):
    kind: str
    payload: dict


def create_app() -> FastAPI:
    app = FastAPI(title="TaskForge", version="0.4.0")

    @app.get("/health")
    def health() -> dict:
        return {"ok": True}

    @app.post("/jobs")
    def enqueue_job(req: EnqueueRequest) -> dict:
        settings = get_settings()
        conn = db.connect(settings.db_path)
        db.init_db(conn)
        job_id = db.enqueue(conn, kind=req.kind, payload=req.payload)
        return {"id": job_id}

    @app.get("/jobs/{job_id}")
    def get_job(job_id: int) -> dict:
        settings = get_settings()
        conn = db.connect(settings.db_path)
        db.init_db(conn)
        job = db.fetch_job(conn, job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="job not found")
        return {
            "id": job.id,
            "kind": job.kind,
            "payload": job.payload,
            "status": job.status,
            "result": job.result,
            "created_at": job.created_at,
            "updated_at": job.updated_at,
        }

    return app


app = create_app()
