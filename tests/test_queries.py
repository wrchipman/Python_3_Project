"""Tests for the SQLAlchemy models, mapping and queries on a temporary database."""

import tempfile
import unittest
from datetime import date
from pathlib import Path

from sqlalchemy.exc import IntegrityError

from dashboard.account import Account
from dashboard.credit_account import CreditAccount
from dashboard.db import queries
from dashboard.db.mapping import account_to_model, model_to_account
from dashboard.db.models import AccountModel, Base, TransactionModel
from dashboard.db.session import get_engine, get_session
from dashboard.savings_account import SavingsAccount
from dashboard.transaction import Transaction


class TestQueries(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        engine = get_engine(Path(temp.name) / "test.db")
        self.addCleanup(engine.dispose)  # Windows cannot delete an open database
        Base.metadata.create_all(engine)
        self.session = get_session(engine)
        self.addCleanup(self.session.close)
        self.account = Account("a", "checking")
        queries.insert_account(self.session, self.account)

    def make(self, when: str, owner: str | None = None) -> Transaction:
        return Transaction(1.0, when, "Food", "a", account_id=owner or self.account.id)

    def fetch(self) -> list[Transaction]:
        return queries.get_transactions_in_range(
            self.session, self.account.id, date(2026, 3, 1), date(2026, 3, 31)
        )

    def test_account_subtypes_round_trip(self) -> None:
        accounts = (Account("a", "checking", 1), SavingsAccount("s", 2), CreditAccount("c", -3))
        for account in accounts:
            copy = model_to_account(account_to_model(account))
            self.assertIs(type(copy), type(account))
            self.assertEqual(copy.to_dict(), account.to_dict())

    def test_range_and_relationship(self) -> None:
        for when in ("2026-03-31", "2026-04-02", "2026-03-01"):
            queries.insert_transaction(self.session, self.make(when))
        self.assertEqual([t.date for t in self.fetch()], ["2026-03-01", "2026-03-31"])
        model = self.session.get(AccountModel, self.account.id)
        assert model is not None
        self.assertEqual(len(model.transactions), 3)
        first: TransactionModel = model.transactions[0]
        self.assertIs(first.account, model)

    def test_id_survives(self) -> None:
        original = self.make("2026-03-05")
        queries.insert_transaction(self.session, original)
        self.assertEqual(self.fetch()[0].to_dict(), original.to_dict())

    def test_errors(self) -> None:
        with self.assertRaises(ValueError):
            queries.insert_transaction(self.session, Transaction(1.0, "2026-03-01", "x", "a"))
        with self.assertRaises(IntegrityError):
            queries.insert_transaction(self.session, self.make("2026-03-01", "nobody"))

    def test_batch_rolls_back(self) -> None:
        with self.assertRaises(IntegrityError):
            queries.insert_transactions_atomic(
                self.session, [self.make("2026-03-01"), self.make("2026-03-02", "nobody")]
            )
        self.assertEqual(self.fetch(), [])
