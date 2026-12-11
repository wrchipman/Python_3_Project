"""Tests for the account registry and Dashboard.net_worth."""


from dashboard.account import Account
from dashboard.base_account import BaseAccount
from dashboard.dashboard import Dashboard
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


def test_registry_keys() -> None:
    assert sorted(BaseAccount.registry) == ["checking", "credit", "savings"]


def test_net_worth_is_cached_until_invalidated() -> None:
    dashboard = Dashboard(InMemoryTransactionRepository(), InMemoryAccountRepository())
    account = Account("a", "checking", 10.0)
    dashboard.add_account(account)
    assert dashboard.net_worth == 10.0
    account.deposit(5.0)
    assert dashboard.net_worth == 10.0  # stored; deposit bypasses Dashboard
    assert "net_worth" in dashboard.__dict__
    dashboard.add_account(Account("b", "checking", 1.0))
    assert dashboard.net_worth == 16.0
    assert not hasattr(dashboard, "typo")
