"""Read-only account routes."""

from datetime import date

from fastapi import APIRouter, Depends, HTTPException

from dashboard.api.dependencies import get_account_repository, get_transaction_repository
from dashboard.api.schemas import AccountOut, TransactionOut, to_account_out, to_transaction_out
from dashboard.errors import AccountNotFoundError
from dashboard.repository import AccountRepository, TransactionRepository

router = APIRouter()


@router.get("/accounts/{account_id}/transactions", response_model=list[TransactionOut])
def list_transactions(
    account_id: str,
    start: date | None = None,
    end: date | None = None,
    repository: TransactionRepository = Depends(get_transaction_repository),
    accounts: AccountRepository = Depends(get_account_repository),
) -> list[TransactionOut]:
    try:
        accounts.get(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc
    if start is None and end is None:
        found = repository.get_by_account(account_id)
    elif start is not None and end is not None:
        found = repository.get_by_date_range(account_id, start, end)
    else:
        raise HTTPException(status_code=422, detail="Provide both start and end, or neither")
    return [to_transaction_out(transaction) for transaction in found]


@router.get("/accounts/{account_id}", response_model=AccountOut)
def get_account(
    account_id: str, accounts: AccountRepository = Depends(get_account_repository)
) -> AccountOut:
    try:
        account = accounts.get(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc
    return to_account_out(account)
