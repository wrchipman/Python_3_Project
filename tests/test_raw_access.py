"""Tests for the sqlite3 access layer against an in-memory database."""

import ast
import inspect
import sqlite3
from collections.abc import Iterator
from datetime import date

import pytest

from dashboard.account import Account
from dashboard.db import raw_access
from dashboard.transaction import Transaction


@pytest.fixture
def account() -> Account:
    return Account("a", "checking")


@pytest.fixture
def conn(account: Account) -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(":memory:")
    raw_access.create_schema(connection)
    raw_access.insert_account(connection, account)
    yield connection
    connection.close()


def make(account: Account, when: str, amount: float = 1.0) -> Transaction:
    return Transaction(amount, when, "Food", "a", account_id=account.id)


def count(conn: sqlite3.Connection) -> int:
    return int(conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0])


def test_round_trip_and_inclusive_range(conn: sqlite3.Connection, account: Account) -> None:
    first, last = make(account, "2026-03-01"), make(account, "2026-03-31")
    for transaction in (make(account, "2026-04-02"), last, first):
        raw_access.insert_transaction(conn, transaction)
    got = raw_access.get_transactions_in_range(
        conn, account.id, date(2026, 3, 1), date(2026, 3, 31)
    )
    assert [t.to_dict() for t in got] == [first.to_dict(), last.to_dict()]


def test_missing_account_id(conn: sqlite3.Connection) -> None:
    with pytest.raises(ValueError):
        raw_access.insert_transaction(conn, Transaction(1.0, "2026-01-01", "x", "a"))


def test_unknown_account(conn: sqlite3.Connection) -> None:
    with pytest.raises(sqlite3.IntegrityError):
        raw_access.insert_transaction(
            conn, Transaction(1.0, "2026-01-01", "x", "a", account_id="nobody")
        )


def test_database_rejects_negative_amount(conn: sqlite3.Connection, account: Account) -> None:
    raw_access.insert_transaction(conn, make(account, "2026-01-01"))
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("UPDATE transactions SET amount = ?", (-1,))


def test_batch_rolls_back(conn: sqlite3.Connection, account: Account) -> None:
    bad = Transaction(1.0, "2026-01-02", "Food", "a", account_id="nobody")
    with pytest.raises(sqlite3.IntegrityError):
        raw_access.insert_transactions_atomic(conn, [make(account, "2026-01-01"), bad])
    assert count(conn) == 0


def test_injection_text_is_just_a_value(conn: sqlite3.Connection, account: Account) -> None:
    raw_access.insert_transaction(conn, make(account, "2026-01-01"))
    got = raw_access.get_transactions_in_range(
        conn, "x' OR '1'='1", date(2026, 1, 1), date(2026, 12, 31)
    )
    assert got == []


def test_no_f_string_reaches_execute() -> None:
    for node in ast.walk(ast.parse(inspect.getsource(raw_access))):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr.startswith("execute"):
                parts = ast.walk(node.args[0])
                assert not any(isinstance(p, ast.JoinedStr) for p in parts)
