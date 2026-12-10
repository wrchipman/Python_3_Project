"""Conversions between domain objects and models."""

from typing import Any

from dashboard.base_account import BaseAccount
from dashboard.db.models import AccountModel, TransactionModel
from dashboard.transaction import Transaction


def account_to_model(account: BaseAccount) -> AccountModel:
    kind = next(key for key, cls in BaseAccount.registry.items() if cls is type(account))
    data = account.to_dict()
    return AccountModel(
        id=account.id,
        type=kind,
        name=data["name"],
        balance=account.balance,
        interest_rate=data.get("interest_rate"),
        credit_limit=data.get("credit_limit"),
    )


def model_to_account(model: AccountModel) -> BaseAccount:
    data: dict[str, Any] = {
        "id": model.id,
        "name": model.name,
        "account_type": model.type,
        "balance": model.balance,
    }
    if model.interest_rate is not None:
        data["interest_rate"] = model.interest_rate
    if model.credit_limit is not None:
        data["credit_limit"] = model.credit_limit
    return BaseAccount.registry[model.type].from_dict(data)


def transaction_to_model(transaction: Transaction) -> TransactionModel:
    if transaction.account_id is None:
        raise ValueError("transaction has no account_id")
    return TransactionModel(
        id=transaction.id,
        account_id=transaction.account_id,
        account_name=transaction.account_name,
        amount=transaction.amount,
        category=transaction.category,
        date=transaction.date,
        description=transaction.description,
    )


def model_to_transaction(model: TransactionModel) -> Transaction:
    return Transaction(
        model.amount,
        model.date,
        model.category,
        model.account_name,
        model.description,
        id=model.id,
        account_id=model.account_id,
    )
