"""SQLAlchemy models, mapping and queries."""

from datetime import date

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from dashboard.account import Account
from dashboard.credit_account import CreditAccount
from dashboard.db import queries
from dashboard.db.mapping import account_to_model, model_to_account
from dashboard.db.models import AccountModel
from dashboard.savings_account import SavingsAccount
from dashboard.transaction import Transaction


@pytest.fixture
def account(in_memory_db_session: Session) -> Account:
    stored = Account("a", "checking")
    queries.insert_account(in_memory_db_session, stored)
    return stored


def make(when: str, owner: str) -> Transaction:
    return Transaction(1.0, when, "Food", "a", account_id=owner)


def fetch(session: Session, account: Account) -> list[Transaction]:
    return queries.get_transactions_in_range(
        session, account.id, date(2026, 3, 1), date(2026, 3, 31)
    )


@pytest.mark.parametrize(
    "original",
    [Account("a", "checking", 1), SavingsAccount("s", 2), CreditAccount("c", -3)],
    ids=["checking", "savings", "credit"],
)
def test_account_subtypes_round_trip(original: Account) -> None:
    copy = model_to_account(account_to_model(original))
    assert type(copy) is type(original)
    assert copy.to_dict() == original.to_dict()


def test_range_and_relationship(in_memory_db_session: Session, account: Account) -> None:
    for when in ("2026-03-31", "2026-04-02", "2026-03-01"):
        queries.insert_transaction(in_memory_db_session, make(when, account.id))
    assert [t.date for t in fetch(in_memory_db_session, account)] == ["2026-03-01", "2026-03-31"]
    model = in_memory_db_session.get(AccountModel, account.id)
    assert model is not None
    assert len(model.transactions) == 3
    assert model.transactions[0].account is model


def test_id_survives(in_memory_db_session: Session, account: Account) -> None:
    original = make("2026-03-05", account.id)
    queries.insert_transaction(in_memory_db_session, original)
    assert fetch(in_memory_db_session, account)[0].to_dict() == original.to_dict()


def test_missing_account_id(in_memory_db_session: Session) -> None:
    with pytest.raises(ValueError):
        queries.insert_transaction(in_memory_db_session, Transaction(1.0, "2026-03-01", "x", "a"))


def test_unknown_account(in_memory_db_session: Session) -> None:
    with pytest.raises(IntegrityError):
        queries.insert_transaction(in_memory_db_session, make("2026-03-01", "nobody"))


def test_batch_rolls_back(in_memory_db_session: Session, account: Account) -> None:
    with pytest.raises(IntegrityError):
        queries.insert_transactions_atomic(
            in_memory_db_session,
            [make("2026-03-01", account.id), make("2026-03-02", "nobody")],
        )
    assert fetch(in_memory_db_session, account) == []
