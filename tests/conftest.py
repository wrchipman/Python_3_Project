"""Shared fixtures."""

from collections.abc import Iterator
from typing import Any

import pytest
from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from dashboard.account import Account
from dashboard.db.models import Base
from dashboard.db.sqlalchemy_repository import (
    SqlAlchemyAccountRepository,
    SqlAlchemyTransactionRepository,
)
from dashboard.repository import AccountRepository, TransactionRepository
from dashboard.transaction import Transaction


# Module scope: tests only read it, so one per test file is enough.
@pytest.fixture(scope="module")
def sample_account() -> Account:
    return Account("Checking", "checking", 100.0)


# Function scope: add_transaction writes account_id onto it, so tests must not share one.
@pytest.fixture
def sample_transaction() -> Transaction:
    return Transaction(12.5, "2026-01-15", "Groceries", "Checking")


# Function scope: every test gets its own empty database.
@pytest.fixture
def in_memory_engine() -> Iterator[Engine]:
    engine = create_engine(
        "sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False}
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection: Any, connection_record: Any) -> None:
        dbapi_connection.execute("PRAGMA foreign_keys = ON")

    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


# Function scope: a session holds uncommitted state that must not cross tests.
@pytest.fixture
def in_memory_db_session(in_memory_engine: Engine) -> Iterator[Session]:
    with Session(in_memory_engine) as session:
        yield session


# Function scope: it is bound to the per-test engine.
@pytest.fixture
def sqlalchemy_repository(in_memory_engine: Engine) -> TransactionRepository:
    return SqlAlchemyTransactionRepository(sessionmaker(bind=in_memory_engine))


# Function scope: it is bound to the per-test engine.
@pytest.fixture
def sqlalchemy_account_repository(in_memory_engine: Engine) -> AccountRepository:
    return SqlAlchemyAccountRepository(sessionmaker(bind=in_memory_engine))
