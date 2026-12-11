"""Tests for the lazy transaction pipelines."""

from collections.abc import Iterator
from datetime import date
from functools import partial

import pytest

from dashboard.category import Category
from dashboard.pipelines import (
    filter_transactions,
    running_total,
    transactions_by_category,
    transactions_by_date_range,
)
from dashboard.transaction import Transaction


def sample() -> list[Transaction]:
    return [
        Transaction(25.0, "2026-01-03", "Food", "a"),
        Transaction(10.5, "2026-01-10", " food ", "a"),
        Transaction(7.0, "2026-01-20", "Rent", "a"),
    ]


def test_date_range() -> None:
    kept = transactions_by_date_range(sample(), date(2026, 1, 5), date(2026, 1, 25))
    assert [t.date for t in kept] == ["2026-01-10", "2026-01-20"]


def test_chain_of_two_filters() -> None:
    kept = filter_transactions(
        sample(),
        partial(transactions_by_date_range, start=date(2026, 1, 5), end=date(2026, 1, 25)),
        partial(
            transactions_by_category, category=Category(name="food", category_type="expense")
        ),
    )
    assert [t.amount for t in kept] == [10.5]


def test_running_total() -> None:
    total = running_total()
    assert next(total) == 0.0
    first, second, _ = sample()
    assert total.send(first) == 25.0
    assert total.send(second) == 35.5
    total.close()
    with pytest.raises(StopIteration):
        next(total)


def test_laziness() -> None:
    produced = 0

    def source() -> Iterator[Transaction]:
        nonlocal produced
        for transaction in sample():
            produced += 1
            yield transaction

    next(filter_transactions(source()))
    assert produced < len(sample())
