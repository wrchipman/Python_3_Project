"""Read-only account routes."""

from datetime import date
from pathlib import Path

from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from dashboard.api.schemas import AccountOut, TransactionOut, to_account_out, to_transaction_out
from dashboard.db.session import get_engine, get_session
from dashboard.db.sqlalchemy_repository import (
    SqlAlchemyAccountRepository,
    SqlAlchemyTransactionRepository,
)
from dashboard.errors import AccountNotFoundError
from dashboard.repository import AccountRepository, TransactionRepository

router = APIRouter()

_engine = get_engine(Path("data/dashboard.db"))


def _new_session() -> Session:
    return get_session(_engine)


def get_transaction_repository() -> TransactionRepository:
    return SqlAlchemyTransactionRepository(_new_session)


def get_account_repository() -> AccountRepository:
    return SqlAlchemyAccountRepository(_new_session)


@router.get("/accounts/{account_id}/transactions", response_model=list[TransactionOut])
def list_transactions(
    account_id: str, start: date | None = None, end: date | None = None
) -> list[TransactionOut]:
    try:
        get_account_repository().get(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc
    repository = get_transaction_repository()
    if start is None and end is None:
        found = repository.get_by_account(account_id)
    elif start is not None and end is not None:
        found = repository.get_by_date_range(account_id, start, end)
    else:
        raise HTTPException(status_code=422, detail="Provide both start and end, or neither")
    return [to_transaction_out(transaction) for transaction in found]


@router.get("/accounts/{account_id}", response_model=AccountOut)
def get_account(account_id: str) -> AccountOut:
    try:
        account = get_account_repository().get(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc
    return to_account_out(account)
