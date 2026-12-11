"""Repository implementations on SQLAlchemy. One short session per call."""

from collections.abc import Callable
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from dashboard.base_account import BaseAccount
from dashboard.db import queries
from dashboard.db.mapping import model_to_account, model_to_transaction, transaction_to_model
from dashboard.db.models import AccountModel, CategoryModel, TransactionModel
from dashboard.errors import AccountNotFoundError
from dashboard.transaction import Transaction


class SqlAlchemyTransactionRepository:
    def __init__(self, session_factory: Callable[[], Session]) -> None:
        self._sessions = session_factory

    def add(self, transaction: Transaction) -> None:
        with self._sessions() as session:
            queries.insert_transaction(session, transaction)

    def add_batch(self, transactions: list[Transaction]) -> None:
        # One lookup for all categories and one flush for all rows, not one of
        # each per transaction. Closing without commit rolls everything back.
        names = {transaction.category for transaction in transactions}
        known = select(CategoryModel.name).where(CategoryModel.name.in_(names))
        with self._sessions() as session:
            missing = names - set(session.scalars(known))
            session.add_all(CategoryModel(name=name) for name in missing)
            session.flush()
            session.add_all(transaction_to_model(transaction) for transaction in transactions)
            session.commit()

    def get_by_account(self, account_id: str) -> list[Transaction]:
        statement = (
            select(TransactionModel)
            .where(TransactionModel.account_id == account_id)
            .order_by(TransactionModel.date)
        )
        with self._sessions() as session:
            return [model_to_transaction(model) for model in session.scalars(statement)]

    def get_by_date_range(self, account_id: str, start: date, end: date) -> list[Transaction]:
        with self._sessions() as session:
            return queries.get_transactions_in_range(session, account_id, start, end)


class SqlAlchemyAccountRepository:
    def __init__(self, session_factory: Callable[[], Session]) -> None:
        self._sessions = session_factory

    def add(self, account: BaseAccount) -> None:
        with self._sessions() as session:
            queries.insert_account(session, account)

    def get(self, account_id: str) -> BaseAccount:
        with self._sessions() as session:
            model = session.get(AccountModel, account_id)
            if model is None:
                raise AccountNotFoundError(account_id)
            return model_to_account(model)

    def list_all(self) -> list[BaseAccount]:
        with self._sessions() as session:
            return [model_to_account(model) for model in session.scalars(select(AccountModel))]
