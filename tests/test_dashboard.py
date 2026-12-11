"""Dashboard.get_net_worth."""

import pytest

from dashboard.account import Account
from dashboard.dashboard import Dashboard
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


def empty_dashboard() -> Dashboard:
    return Dashboard(InMemoryTransactionRepository(), InMemoryAccountRepository())


@pytest.fixture
def checking() -> Account:
    return Account("Checking", "checking", 500.0)


@pytest.fixture
def dashboard(checking: Account) -> Dashboard:
    board = empty_dashboard()
    board.add_account(checking)
    board.add_account(Account("Savings", "savings", 300.0))
    return board


def test_get_net_worth_sums_all_balances(dashboard: Dashboard) -> None:
    assert dashboard.get_net_worth() == 800.0


def test_get_net_worth_with_no_accounts() -> None:
    assert empty_dashboard().get_net_worth() == 0.0


def test_get_net_worth_updates_after_deposit(dashboard: Dashboard, checking: Account) -> None:
    checking.deposit(200.0)
    assert dashboard.get_net_worth() == 1000.0
