"""Tests for the account cache, the back-reference and the live count."""

import gc
import pickle
import weakref

import pytest

from dashboard.account import Account
from dashboard.cache import AccountCache
from dashboard.dashboard import Dashboard
from dashboard.diagnostics import count_live_accounts
from dashboard.errors import AccountNotFoundError
from dashboard.transaction import Transaction
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


def test_cache_does_not_keep_accounts_alive() -> None:
    cache = AccountCache()
    account = Account("a", "checking")
    account_id = account.id
    cache.put(account)
    del account
    assert cache.get(account_id) is None


def test_get_account_uses_the_cache() -> None:
    dashboard = Dashboard(InMemoryTransactionRepository(), InMemoryAccountRepository())
    account = Account("a", "checking")
    dashboard.add_account(account)
    assert dashboard.get_account(account.id) is account
    assert dashboard.get_account(account.id) is account
    with pytest.raises(AccountNotFoundError):
        dashboard.get_account("missing")


def test_account_is_freed_without_the_collector() -> None:
    account = Account("a", "checking")
    transaction = Transaction(1.0, "2026-01-01", "x", "a")
    account.add_transaction(transaction)
    probe = weakref.ref(account)
    del account
    assert probe() is None


def test_back_reference_is_invisible() -> None:
    plain = Transaction(1.0, "2026-01-01", "x", "a")
    linked = Transaction(1.0, "2026-01-01", "x", "a")
    account = Account("a", "checking")
    account.add_transaction(linked)
    assert plain == linked
    saved = linked.to_dict()
    assert "account" not in saved
    assert saved["account_id"] == account.id
    for key in ("amount", "date", "category", "account_name", "description"):
        assert saved[key] == plain.to_dict()[key]
    assert pickle.loads(pickle.dumps(linked)).account is None


def test_id_survives_a_round_trip() -> None:
    account = Account("a", "checking")
    assert Account.from_dict(account.to_dict()).id == account.id


def test_live_count() -> None:
    gc.collect()
    start = count_live_accounts()  # other test cases may still hold accounts
    first, second = Account("a", "checking"), Account("b", "checking")
    assert count_live_accounts() - start == 2
    del second
    assert count_live_accounts() - start == 1
    assert first.name == "a"
