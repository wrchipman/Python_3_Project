"""The command line's names, output and exit codes."""

from pathlib import Path

import pytest
from sqlalchemy.orm import sessionmaker
from typer.testing import CliRunner

from dashboard.account import Account
from dashboard.cli import app
from dashboard.dashboard import Dashboard
from dashboard.db.models import Base
from dashboard.db.session import get_engine
from dashboard.db.sqlalchemy_repository import SqlAlchemyAccountRepository
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository

runner = CliRunner()


def test_help_lists_the_commands() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    for name in ("import", "serve", "net-worth"):
        assert name in result.output


def test_import_without_account_id_is_a_usage_error() -> None:
    result = runner.invoke(app, ["import", "march.csv"])
    assert result.exit_code == 2
    assert "Missing option" in result.output  # the option name is split by colour codes in CI


def test_net_worth_matches_the_dashboard(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    db_path = tmp_path / "cli.db"
    monkeypatch.setenv("DASHBOARD_DB_PATH", str(db_path))
    engine = get_engine(db_path)
    Base.metadata.create_all(engine)
    account = Account("Checking", "checking", 250.0)
    SqlAlchemyAccountRepository(sessionmaker(bind=engine)).add(account)
    engine.dispose()
    expected = Dashboard(InMemoryTransactionRepository(), InMemoryAccountRepository())
    expected.add_account(account)

    result = runner.invoke(app, ["net-worth", account.id])

    assert result.exit_code == 0
    assert result.output.strip() == str(expected.net_worth)
