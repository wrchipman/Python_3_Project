"""Tests for serialize/deserialize and the retry decorator."""

from collections.abc import Callable
from datetime import date

import pytest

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


@pytest.mark.parametrize(
    "obj",
    [
        Account("a", "checking", 1.0),
        SavingsAccount("s", 2.0),
        CreditAccount("c", 3.0),
        Transaction(4.0, "2026-01-01", "x", "a"),
    ],
    ids=["checking", "savings", "credit", "transaction"],
)
def test_round_trip(obj: Account | Transaction) -> None:
    copy = deserialize(serialize(obj))
    assert type(copy) is type(obj)
    assert copy == obj


def test_retry() -> None:
    assert retry(3)(fails_twice())() == "ok"
    with pytest.raises(RuntimeError, match="failure 2"):
        retry(2)(fails_twice())()


def test_month_bucket_is_cached() -> None:
    month_bucket.cache_clear()
    assert month_bucket(date(2025, 3, 4)) == "2025-03"
    month_bucket(date(2025, 3, 4))
    assert month_bucket.cache_info().hits == 1
