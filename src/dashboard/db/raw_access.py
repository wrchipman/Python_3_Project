"""Hand-written sqlite3 access. Every value goes through a ? placeholder."""

import sqlite3
from datetime import date
from importlib.resources import files

from dashboard.account import Account
from dashboard.base_account import BaseAccount
from dashboard.transaction import Transaction


def create_schema(conn: sqlite3.Connection) -> None:
    """Turn on foreign keys and create the three tables."""
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(files("dashboard.db").joinpath("schema.sql").read_text(encoding="utf-8"))


def insert_account(conn: sqlite3.Connection, account: Account) -> None:
    """Store one account row."""
    kind = next(key for key, cls in BaseAccount.registry.items() if cls is type(account))
    data = account.to_dict()
    with conn:
        conn.execute(
            "INSERT INTO accounts (id, type, name, balance, interest_rate, credit_limit) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                account.id,
                kind,
                account.name,
                account.balance,
                data.get("interest_rate"),
                data.get("credit_limit"),
            ),
        )


def _insert_row(conn: sqlite3.Connection, transaction: Transaction) -> None:
    """Insert one transaction and its category inside the caller's transaction."""
    if transaction.account_id is None:
        raise ValueError("transaction has no account_id")
    conn.execute("INSERT OR IGNORE INTO categories (name) VALUES (?)", (transaction.category,))
    conn.execute(
        "INSERT INTO transactions "
        "(id, account_id, account_name, amount, category, date, description) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            transaction.id,
            transaction.account_id,
            transaction.account_name,
            transaction.amount,
            transaction.category,
            transaction.date,
            transaction.description,
        ),
    )


def insert_transaction(conn: sqlite3.Connection, transaction: Transaction) -> None:
    """Store one transaction.

    Raises:
        ValueError: If the transaction has no account_id.
    """
    with conn:
        _insert_row(conn, transaction)


def get_transactions_in_range(
    conn: sqlite3.Connection, account_id: str, start: date, end: date
) -> list[Transaction]:
    """Return the account's transactions from start to end inclusive, oldest first."""
    rows = conn.execute(
        "SELECT amount, date, category, account_name, description, id, account_id "
        "FROM transactions WHERE account_id = ? AND date BETWEEN ? AND ? ORDER BY date",
        (account_id, start.isoformat(), end.isoformat()),
    ).fetchall()
    return [
        Transaction(
            amount, when, category, account_name, description, id=row_id, account_id=owner
        )
        for amount, when, category, account_name, description, row_id, owner in rows
    ]


def insert_transactions_atomic(conn: sqlite3.Connection, transactions: list[Transaction]) -> None:
    """Store every transaction or none of them."""
    with conn:
        for transaction in transactions:
            _insert_row(conn, transaction)
