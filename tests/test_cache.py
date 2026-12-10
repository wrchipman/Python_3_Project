"""Tests for the account cache, the back-reference and the live count."""

import gc
import pickle
import unittest
import weakref

from dashboard.account import Account
from dashboard.cache import AccountCache
from dashboard.dashboard import Dashboard
from dashboard.diagnostics import count_live_accounts
from dashboard.errors import AccountNotFoundError
from dashboard.transaction import Transaction
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


class TestCacheAndBackReference(unittest.TestCase):
    def test_cache_does_not_keep_accounts_alive(self) -> None:
        cache = AccountCache()
        account = Account("a", "checking")
        account_id = account.id
        cache.put(account)
        del account
        self.assertIsNone(cache.get(account_id))

    def test_get_account_uses_the_cache(self) -> None:
        dashboard = Dashboard(InMemoryTransactionRepository(), InMemoryAccountRepository())
        account = Account("a", "checking")
        dashboard.add_account(account)
        self.assertIs(dashboard.get_account(account.id), account)
        self.assertIs(dashboard.get_account(account.id), account)
        with self.assertRaises(AccountNotFoundError):
            dashboard.get_account("missing")

    def test_account_is_freed_without_the_collector(self) -> None:
        account = Account("a", "checking")
        transaction = Transaction(1.0, "2026-01-01", "x", "a")
        account.add_transaction(transaction)
        probe = weakref.ref(account)
        del account
        self.assertIsNone(probe())

    def test_back_reference_is_invisible(self) -> None:
        plain = Transaction(1.0, "2026-01-01", "x", "a")
        linked = Transaction(1.0, "2026-01-01", "x", "a")
        account = Account("a", "checking")
        account.add_transaction(linked)
        self.assertEqual(plain, linked)
        saved = linked.to_dict()
        self.assertNotIn("account", saved)
        self.assertEqual(saved["account_id"], account.id)
        for key in ("amount", "date", "category", "account_name", "description"):
            self.assertEqual(saved[key], plain.to_dict()[key])
        self.assertIsNone(pickle.loads(pickle.dumps(linked)).account)

    def test_id_survives_a_round_trip(self) -> None:
        account = Account("a", "checking")
        self.assertEqual(Account.from_dict(account.to_dict()).id, account.id)

    def test_live_count(self) -> None:
        gc.collect()
        start = count_live_accounts()  # other test cases may still hold accounts
        first, second = Account("a", "checking"), Account("b", "checking")
        self.assertEqual(count_live_accounts() - start, 2)
        del second
        self.assertEqual(count_live_accounts() - start, 1)
        self.assertEqual(first.name, "a")
