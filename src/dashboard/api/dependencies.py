"""What the routes receive through Depends."""

import os
from functools import cache
from pathlib import Path

from fastapi import Header, HTTPException
from sqlalchemy import Engine
from sqlalchemy.orm import Session

from dashboard.db.session import db_path_from_env, get_engine, get_session
from dashboard.db.sqlalchemy_repository import (
    SqlAlchemyAccountRepository,
    SqlAlchemyTransactionRepository,
)
from dashboard.repository import AccountRepository, TransactionRepository


@cache
def _engine_for(db_path: Path) -> Engine:
    """One engine per database file, not one per request."""
    return get_engine(db_path)


def _new_session() -> Session:
    return get_session(_engine_for(db_path_from_env()))


def get_transaction_repository() -> TransactionRepository:
    return SqlAlchemyTransactionRepository(_new_session)


def get_account_repository() -> AccountRepository:
    return SqlAlchemyAccountRepository(_new_session)


async def verify_api_key(x_api_key: str = Header(...)) -> None:
    expected = os.environ.get("DASHBOARD_API_KEY")
    if expected is None or x_api_key != expected:
        raise HTTPException(status_code=403, detail="Invalid API key")
