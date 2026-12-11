"""The `dashboard` command: a front end over code that already exists."""

import asyncio
from pathlib import Path

import typer
import uvicorn

from dashboard.account import Account
from dashboard.api.dependencies import get_account_repository, get_transaction_repository
from dashboard.dashboard import Dashboard
from dashboard.importing import import_statements_async

app = typer.Typer()


@app.command(name="import")
def import_(
    files: list[Path],
    account_id: str = typer.Option(..., "--account-id"),
) -> None:
    """Import statement files into one account."""
    transactions, failed = asyncio.run(
        import_statements_async(files, get_transaction_repository(), account_id)
    )
    names = ", ".join(path.name for path in failed) or "none"
    typer.echo(f"Imported {len(transactions)} transactions; failed files: {names}")


@app.command()
def serve(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Run the API server."""
    uvicorn.run("dashboard.api.main:app", host=host, port=port)


@app.command(name="net-worth")
def net_worth(account_ids: list[str]) -> None:
    """Print the net worth of the given accounts."""
    accounts = get_account_repository()
    dashboard = Dashboard(get_transaction_repository(), accounts)
    for account_id in account_ids:
        account = accounts.get(account_id)
        assert isinstance(account, Account)
        dashboard.add_account(account)
    typer.echo(dashboard.net_worth)
