"""Tests for the sqlite3 access layer against an in-memory database."""

import ast
import inspect
import sqlite3
import unittest
from datetime import date

from dashboard.account import Account
from dashboard.db import raw_access
from dashboard.transaction import Transaction


class TestRawAccess(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
        raw_access.create_schema(self.conn)
        self.account = Account("a", "checking")
        raw_access.insert_account(self.conn, self.account)

    def make(self, when: str, amount: float = 1.0) -> Transaction:
        return Transaction(amount, when, "Food", "a", account_id=self.account.id)

    def fetch(self, start: date, end: date) -> list[Transaction]:
        return raw_access.get_transactions_in_range(self.conn, self.account.id, start, end)

    def count(self) -> int:
        row = self.conn.execute("SELECT COUNT(*) FROM transactions").fetchone()
        return int(row[0])

    def test_round_trip_and_inclusive_range(self) -> None:
        first, last, outside = self.make("2026-03-01"), self.make("2026-03-31"), self.make(
            "2026-04-02"
        )
        for transaction in (outside, last, first):
            raw_access.insert_transaction(self.conn, transaction)
        got = self.fetch(date(2026, 3, 1), date(2026, 3, 31))
        self.assertEqual([t.to_dict() for t in got], [first.to_dict(), last.to_dict()])

    def test_missing_account_id(self) -> None:
        with self.assertRaises(ValueError):
            raw_access.insert_transaction(self.conn, Transaction(1.0, "2026-01-01", "x", "a"))

    def test_unknown_account(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            raw_access.insert_transaction(
                self.conn, Transaction(1.0, "2026-01-01", "x", "a", account_id="nobody")
            )

    def test_database_rejects_negative_amount(self) -> None:
        raw_access.insert_transaction(self.conn, self.make("2026-01-01"))
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("UPDATE transactions SET amount = ?", (-1,))

    def test_batch_rolls_back(self) -> None:
        bad = Transaction(1.0, "2026-01-02", "Food", "a", account_id="nobody")
        with self.assertRaises(sqlite3.IntegrityError):
            raw_access.insert_transactions_atomic(self.conn, [self.make("2026-01-01"), bad])
        self.assertEqual(self.count(), 0)

    def test_injection_text_is_just_a_value(self) -> None:
        raw_access.insert_transaction(self.conn, self.make("2026-01-01"))
        got = raw_access.get_transactions_in_range(
            self.conn, "x' OR '1'='1", date(2026, 1, 1), date(2026, 12, 31)
        )
        self.assertEqual(got, [])

    def test_no_f_string_reaches_execute(self) -> None:
        for node in ast.walk(ast.parse(inspect.getsource(raw_access))):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                if node.func.attr.startswith("execute"):
                    parts = ast.walk(node.args[0])
                    self.assertFalse(any(isinstance(p, ast.JoinedStr) for p in parts))
