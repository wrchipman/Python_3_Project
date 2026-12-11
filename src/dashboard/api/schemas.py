"""Response shapes, separate from the domain classes and the models."""

from datetime import date

from pydantic import BaseModel, Field

from dashboard.base_account import BaseAccount
from dashboard.transaction import Transaction


class TransactionOut(BaseModel):
    id: str
    account_id: str
    amount: float
    category: str
    date: date


class TransactionCreate(BaseModel):
    amount: float = Field(ge=0)
    category: str
    date: date


class AccountOut(BaseModel):
    id: str
    type: str
    balance: float


def to_transaction_out(transaction: Transaction) -> TransactionOut:
    if transaction.account_id is None:
        raise ValueError(f"stored transaction {transaction.id} has no account_id")
    return TransactionOut(
        id=transaction.id,
        account_id=transaction.account_id,
        amount=transaction.amount,
        category=transaction.category,
        date=date.fromisoformat(transaction.date),
    )


def to_account_out(account: BaseAccount) -> AccountOut:
    return AccountOut(
        id=account.id, type=account.to_dict()["account_type"], balance=account.balance
    )
