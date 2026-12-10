"""Session-based versions of the four raw access operations."""

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from dashboard.base_account import BaseAccount
from dashboard.db.mapping import account_to_model, model_to_transaction, transaction_to_model
from dashboard.db.models import CategoryModel, TransactionModel
from dashboard.transaction import Transaction


def insert_account(session: Session, account: BaseAccount) -> None:
    session.add(account_to_model(account))
    session.commit()


def _add(session: Session, transaction: Transaction) -> None:
    """Add one transaction and, if missing, its category. Does not commit."""
    model = transaction_to_model(transaction)
    if session.get(CategoryModel, transaction.category) is None:
        session.add(CategoryModel(name=transaction.category))
        session.flush()
    session.add(model)
    session.flush()


def insert_transaction(session: Session, transaction: Transaction) -> None:
    _add(session, transaction)
    session.commit()


def get_transactions_in_range(
    session: Session, account_id: str, start: date, end: date
) -> list[Transaction]:
    statement = (
        select(TransactionModel)
        .where(
            TransactionModel.account_id == account_id,
            TransactionModel.date.between(start.isoformat(), end.isoformat()),
        )
        .order_by(TransactionModel.date)
    )
    return [model_to_transaction(model) for model in session.scalars(statement)]


def insert_transactions_atomic(session: Session, transactions: list[Transaction]) -> None:
    try:
        for transaction in transactions:
            _add(session, transaction)
        session.commit()
    except Exception:
        session.rollback()
        raise
