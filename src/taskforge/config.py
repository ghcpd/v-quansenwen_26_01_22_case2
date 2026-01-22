from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    db_path: Path
    poll_interval_s: float


def get_settings() -> Settings:
    # Intentionally local-dev friendly defaults.
    db_path_raw = os.getenv("TASKFORGE_DB_PATH", "./taskforge.db")
    poll_interval_raw = os.getenv("TASKFORGE_POLL_INTERVAL_S", "0.25")

    try:
        poll_interval_s = float(poll_interval_raw)
    except ValueError:
        poll_interval_s = 0.25

    return Settings(db_path=Path(db_path_raw), poll_interval_s=poll_interval_s)
