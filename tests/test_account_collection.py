"""AccountCollection behaviour for every account subtype."""

from collections.abc import Callable

import pytest

from dashboard.account import Account
from dashboard.account_collection import AccountCollection
from dashboard.credit_account import CreditAccount
from dashboard.savings_account import SavingsAccount

Factory = Callable[[str, float], Account]


def checking(name: str, balance: float) -> Account:
    return Account(name, "checking", balance)


SUBTYPES = [
    pytest.param(checking, id="checking"),
    pytest.param(SavingsAccount, id="savings"),
    pytest.param(CreditAccount, id="credit"),
]


def filled(make: Factory) -> AccountCollection[Account]:
    collection = AccountCollection[Account]()
    for number, name in enumerate(("a", "b", "c"), start=1):
        collection.add(make(name, float(number)))
    return collection


@pytest.mark.parametrize("make", SUBTYPES)
def test_nested_loops_are_independent(make: Factory) -> None:
    collection = filled(make)
    assert len([(x.name, y.name) for x in collection for y in collection]) == 9


@pytest.mark.parametrize("make", SUBTYPES)
def test_filter_by(make: Factory) -> None:
    assert [a.name for a in filled(make).filter_by(lambda a: a.balance > 1)] == ["b", "c"]


@pytest.mark.parametrize("make", SUBTYPES)
def test_total_balance(make: Factory) -> None:
    assert filled(make).total_balance() == 6.0


def test_empty_collection() -> None:
    assert list(AccountCollection[Account]()) == []
    assert AccountCollection[Account]().total_balance() == 0.0
