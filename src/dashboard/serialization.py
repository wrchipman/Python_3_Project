"""Type-tagged serialization for accounts and transactions."""

from functools import singledispatch
from typing import Any

from dashboard.account import Account
from dashboard.credit_account import CreditAccount
from dashboard.savings_account import SavingsAccount
from dashboard.transaction import Transaction


@singledispatch
def serialize(obj: object) -> dict[str, Any]:
    """Return obj.to_dict() plus a "type" key."""
    raise TypeError(f"cannot serialize {type(obj).__name__}")


@serialize.register
def _serialize_account(obj: Account) -> dict[str, Any]:
    return {**obj.to_dict(), "type": "checking"}


@serialize.register
def _serialize_savings(obj: SavingsAccount) -> dict[str, Any]:
    return {**obj.to_dict(), "type": "savings"}


@serialize.register
def _serialize_credit(obj: CreditAccount) -> dict[str, Any]:
    return {**obj.to_dict(), "type": "credit"}


@serialize.register
def _serialize_transaction(obj: Transaction) -> dict[str, Any]:
    return {**obj.to_dict(), "type": "transaction"}


def deserialize(data: dict[str, Any]) -> Account | CreditAccount | SavingsAccount | Transaction:
    """Rebuild the object named by data["type"] with its from_dict()."""
    classes: dict[str, type[Account] | type[Transaction]] = {
        "checking": Account,
        "savings": SavingsAccount,
        "credit": CreditAccount,
        "transaction": Transaction,
    }
    return classes[data["type"]].from_dict(data)
