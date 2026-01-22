from __future__ import annotations

import argparse
import json
import sys

import uvicorn

from . import db
from .config import get_settings
from .worker import run_worker_loop


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="taskforge")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init-db", help="Create the SQLite schema")

    p_serve = sub.add_parser("serve", help="Run the HTTP API")
    p_serve.add_argument("--host", default="127.0.0.1")
    p_serve.add_argument("--port", type=int, default=8000)

    p_worker = sub.add_parser("run-worker", help="Run the background worker loop")

    p_enqueue = sub.add_parser("enqueue", help="Enqueue a job")
    p_enqueue.add_argument("kind", choices=["uppercase", "reverse"]) 
    p_enqueue.add_argument("--payload", default="{}", help="JSON payload")

    args = parser.parse_args(argv)
    settings = get_settings()

    if args.cmd == "init-db":
        conn = db.connect(settings.db_path)
        db.init_db(conn)
        print(f"Initialized DB at {settings.db_path}")
        return 0

    if args.cmd == "serve":
        uvicorn.run("taskforge.api:app", host=args.host, port=args.port, reload=False)
        return 0

    if args.cmd == "run-worker":
        conn = db.connect(settings.db_path)
        db.init_db(conn)
        run_worker_loop(conn, poll_interval_s=settings.poll_interval_s)
        return 0

    if args.cmd == "enqueue":
        conn = db.connect(settings.db_path)
        db.init_db(conn)
        try:
            payload = json.loads(args.payload)
        except json.JSONDecodeError as e:
            print(f"Invalid JSON payload: {e}", file=sys.stderr)
            return 2
        job_id = db.enqueue(conn, kind=args.kind, payload=payload)
        print(job_id)
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
