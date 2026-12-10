"""Engine and session factory."""

import os
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session


def db_path_from_env() -> Path:
    """DASHBOARD_DB_PATH, or data/dashboard.db when it is not set."""
    return Path(os.environ.get("DASHBOARD_DB_PATH", "data/dashboard.db"))


def get_engine(db_path: Path) -> Engine:
    engine = create_engine(f"sqlite:///{db_path}")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection: Any, connection_record: Any) -> None:
        dbapi_connection.execute("PRAGMA foreign_keys = ON")

    return engine


def get_session(engine: Engine) -> Session:
    return Session(engine)
