"""Tests for iterating an AccountCollection."""

import unittest

from dashboard.account import Account
from dashboard.account_collection import AccountCollection


class TestAccountCollectionIteration(unittest.TestCase):
    def test_nested_loops_are_independent(self) -> None:
        collection = AccountCollection[Account]()
        for name in ("a", "b", "c"):
            collection.add(Account(name, "checking"))
        pairs = [(x.name, y.name) for x in collection for y in collection]
        self.assertEqual(len(pairs), 9)

    def test_empty_collection(self) -> None:
        self.assertEqual(list(AccountCollection[Account]()), [])
