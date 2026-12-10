"""Tests for serialize/deserialize and the retry decorator."""

import unittest
from collections.abc import Callable
from datetime import date

from dashboard.account import Account
from dashboard.credit_account import CreditAccount
from dashboard.decorators import retry
from dashboard.pipelines import month_bucket
from dashboard.savings_account import SavingsAccount
from dashboard.serialization import deserialize, serialize
from dashboard.transaction import Transaction


def fails_twice() -> Callable[[], str]:
    calls = 0

    def flaky() -> str:
        nonlocal calls
        calls += 1
        if calls <= 2:
            raise RuntimeError(f"failure {calls}")
        return "ok"

    return flaky


class TestSerializationAndRetry(unittest.TestCase):
    def test_round_trip(self) -> None:
        objects: list[Account | Transaction] = [
            Account("a", "checking", 1.0),
            SavingsAccount("s", 2.0),
            CreditAccount("c", 3.0),
            Transaction(4.0, "2026-01-01", "x", "a"),
        ]
        for obj in objects:
            copy = deserialize(serialize(obj))
            self.assertIs(type(copy), type(obj))
            self.assertEqual(copy, obj)

    def test_retry(self) -> None:
        self.assertEqual(retry(3)(fails_twice())(), "ok")
        with self.assertRaisesRegex(RuntimeError, "failure 2"):
            retry(2)(fails_twice())()

    def test_month_bucket_is_cached(self) -> None:
        month_bucket.cache_clear()
        self.assertEqual(month_bucket(date(2025, 3, 4)), "2025-03")
        month_bucket(date(2025, 3, 4))
        self.assertEqual(month_bucket.cache_info().hits, 1)
