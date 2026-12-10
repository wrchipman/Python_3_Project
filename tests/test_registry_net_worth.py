"""Tests for the account registry and Dashboard.net_worth."""

import unittest

from dashboard.account import Account
from dashboard.base_account import BaseAccount
from dashboard.dashboard import Dashboard


class TestRegistryAndNetWorth(unittest.TestCase):
    def test_registry_keys(self) -> None:
        self.assertEqual(sorted(BaseAccount.registry), ["checking", "credit", "savings"])

    def test_net_worth_is_computed_not_stored(self) -> None:
        dashboard = Dashboard()
        account = Account("a", "checking", 10.0)
        dashboard.add_account(account)
        self.assertEqual(dashboard.net_worth, 10.0)
        account.deposit(5.0)
        self.assertEqual(dashboard.net_worth, 15.0)
        self.assertNotIn("net_worth", dashboard.__dict__)
        self.assertFalse(hasattr(dashboard, "typo"))
