"""Tests for the account registry and Dashboard.net_worth."""

import unittest

from dashboard.account import Account
from dashboard.base_account import BaseAccount
from dashboard.dashboard import Dashboard
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


class TestRegistryAndNetWorth(unittest.TestCase):
    def test_registry_keys(self) -> None:
        self.assertEqual(sorted(BaseAccount.registry), ["checking", "credit", "savings"])

    def test_net_worth_is_cached_until_invalidated(self) -> None:
        dashboard = Dashboard(InMemoryTransactionRepository(), InMemoryAccountRepository())
        account = Account("a", "checking", 10.0)
        dashboard.add_account(account)
        self.assertEqual(dashboard.net_worth, 10.0)
        account.deposit(5.0)
        self.assertEqual(dashboard.net_worth, 10.0)  # stored; deposit bypasses Dashboard
        self.assertIn("net_worth", dashboard.__dict__)
        dashboard.add_account(Account("b", "checking", 1.0))
        self.assertEqual(dashboard.net_worth, 16.0)
        self.assertFalse(hasattr(dashboard, "typo"))
