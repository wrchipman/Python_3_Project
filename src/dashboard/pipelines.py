"""Lazy transaction filters and a running balance."""

from collections.abc import Callable, Generator, Iterable, Iterator
from datetime import date, datetime
from functools import cache

from dashboard.category import Category
from dashboard.transaction import Transaction


def transactions_by_date_range(
    transactions: Iterable[Transaction], start: date, end: date
) -> Iterator[Transaction]:
    """Yield transactions dated from start through end, both included."""
    for transaction in transactions:
        when = datetime.strptime(transaction.date, Transaction.DATE_FORMAT).date()
        if start <= when <= end:
            yield transaction


def transactions_by_category(
    transactions: Iterable[Transaction], category: Category
) -> Iterator[Transaction]:
    """Yield transactions in category, ignoring case and surrounding spaces."""
    wanted = category.name.strip().casefold()
    for transaction in transactions:
        if transaction.category.strip().casefold() == wanted:
            yield transaction


def filter_transactions(
    transactions: Iterable[Transaction],
    *filters: Callable[[Iterable[Transaction]], Iterator[Transaction]],
) -> Iterator[Transaction]:
    """Chain the filters lazily, in the order given."""
    stream: Iterable[Transaction] = transactions
    for apply_filter in filters:
        stream = apply_filter(stream)
    yield from stream


def running_total() -> Generator[float, Transaction, None]:
    """Prime with next(); each send() adds an amount and returns the balance."""
    balance = 0.0
    while True:
        transaction = yield balance
        balance += transaction.amount


@cache
def month_bucket(d: date) -> str:
    """Return the year and month of a date, for example "2025-03"."""
    return f"{d.year:04d}-{d.month:02d}"
