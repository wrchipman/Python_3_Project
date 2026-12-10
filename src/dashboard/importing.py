"""Importing transaction statement files."""

import csv
import io
import time
from pathlib import Path
from typing import Final, TypedDict

from dashboard.transaction import Transaction

SIMULATED_FILE_LATENCY: Final = 0.05


class RawImportRow(TypedDict):
    """One row of a transactions CSV file, before validation."""

    date: str
    amount: str
    category: str
    account_name: str
    description: str


def _read_statement(file_path: Path) -> str:
    """Read one statement file, simulating a slow source."""
    time.sleep(SIMULATED_FILE_LATENCY)
    return file_path.read_text(encoding="utf-8")


def _parse_statement(text: str) -> list[Transaction]:
    """Turn the text of one CSV statement into validated transactions."""
    rows = [
        RawImportRow(
            date=row["date"],
            amount=row["amount"],
            category=row["category"],
            account_name=row["account_name"],
            description=row["description"],
        )
        for row in csv.DictReader(io.StringIO(text, newline=""))
    ]
    return [Transaction.from_dict(dict(row)) for row in rows]


def import_statements_sync(file_paths: list[Path]) -> list[Transaction]:
    """Return every Transaction from every file, in file order."""
    transactions: list[Transaction] = []
    for file_path in file_paths:
        transactions.extend(_parse_statement(_read_statement(file_path)))
    return transactions
