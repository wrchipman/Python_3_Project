"""db_path_from_env."""

from pathlib import Path

import pytest

from dashboard.db.session import db_path_from_env


def test_set(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DASHBOARD_DB_PATH", "elsewhere.db")
    assert db_path_from_env() == Path("elsewhere.db")


def test_unset(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DASHBOARD_DB_PATH", raising=False)
    assert db_path_from_env() == Path("data/dashboard.db")
