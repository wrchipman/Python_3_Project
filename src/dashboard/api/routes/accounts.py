"""Account routes."""

import asyncio
from datetime import date

from fastapi import APIRouter, Depends, HTTPException

from dashboard.account import Account
from dashboard.api.dependencies import (
    get_account_repository,
    get_transaction_repository,
    verify_api_key,
)
from dashboard.api.schemas import (
    AccountOut,
    TransactionCreate,
    TransactionOut,
    to_account_out,
    to_transaction_out,
)
from dashboard.repository import AccountRepository, TransactionRepository
from dashboard.transaction import Transaction

router = APIRouter()


@router.get("/accounts/{account_id}/transactions", response_model=list[TransactionOut])
async def list_transactions(
    account_id: str,
    start: date | None = None,
    end: date | None = None,
    repository: TransactionRepository = Depends(get_transaction_repository),
    accounts: AccountRepository = Depends(get_account_repository),
) -> list[TransactionOut]:
    await asyncio.to_thread(accounts.get, account_id)  # 404 through the handler
    if start is None and end is None:
        found = await asyncio.to_thread(repository.get_by_account, account_id)
    elif start is not None and end is not None:
        found = await asyncio.to_thread(repository.get_by_date_range, account_id, start, end)
    else:
        raise HTTPException(status_code=422, detail="Provide both start and end, or neither")
    return [to_transaction_out(transaction) for transaction in found]


@router.get("/accounts/{account_id}", response_model=AccountOut)
async def get_account(
    account_id: str, accounts: AccountRepository = Depends(get_account_repository)
) -> AccountOut:
    return to_account_out(await asyncio.to_thread(accounts.get, account_id))


@router.post(
    "/accounts/{account_id}/transactions",
    response_model=TransactionOut,
    dependencies=[Depends(verify_api_key)],
)
async def create_transaction(
    account_id: str,
    payload: TransactionCreate,
    repo: TransactionRepository = Depends(get_transaction_repository),
    accounts: AccountRepository = Depends(get_account_repository),
) -> TransactionOut:
    account = await asyncio.to_thread(accounts.get, account_id)
    assert isinstance(account, Account)
    transaction = Transaction(
        payload.amount,
        payload.date.isoformat(),
        payload.category,
        account.name,
        account_id=account_id,
    )
    await asyncio.to_thread(repo.add, transaction)
    return to_transaction_out(transaction)
