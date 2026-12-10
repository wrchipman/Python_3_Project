"""A generic container for accounts of one account type."""

from collections.abc import Callable, Iterator
from typing import Generic, TypeVar

from dashboard.base_account import BaseAccount

T = TypeVar("T", bound=BaseAccount)


class AccountCollection(Generic[T]):
    """Holds accounts of type T in the order they were added."""

    def __init__(self) -> None:
        self._accounts: list[T] = []

    def add(self, account: T) -> None:
        """Store an account in the collection."""
        self._accounts.append(account)

    def __iter__(self) -> Iterator[T]:
        """Return a new, independent iterator on every call."""
        yield from self._accounts

    def filter_by(self, predicate: Callable[[T], bool]) -> list[T]:
        """Return the accounts for which predicate returns True."""
        return [account for account in self._accounts if predicate(account)]

    def total_balance(self) -> float:
        """Return the sum of all balances, 0.0 when empty."""
        return sum((account.balance for account in self._accounts), 0.0)
