"""Replaces the database: both repository dependencies point at in-memory SQLite,
so the real routes and repositories run without touching data/dashboard.db.
"""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from dashboard.account import Account
from dashboard.api.dependencies import get_account_repository, get_transaction_repository
from dashboard.api.main import app
from dashboard.repository import AccountRepository, TransactionRepository

API_KEY = "test-only-value"


@pytest.fixture
def client(
    monkeypatch: pytest.MonkeyPatch,
    sqlalchemy_repository: TransactionRepository,
    sqlalchemy_account_repository: AccountRepository,
) -> Iterator[TestClient]:
    monkeypatch.setenv("DASHBOARD_API_KEY", API_KEY)
    app.dependency_overrides[get_transaction_repository] = lambda: sqlalchemy_repository
    app.dependency_overrides[get_account_repository] = lambda: sqlalchemy_account_repository
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_create_transaction_route(
    client: TestClient,
    sqlalchemy_repository: TransactionRepository,
    sqlalchemy_account_repository: AccountRepository,
) -> None:
    account = Account("Checking", "checking", 100.0)
    sqlalchemy_account_repository.add(account)
    response = client.post(
        f"/accounts/{account.id}/transactions",
        json={"amount": 12.5, "category": "Dining", "date": "2026-01-15"},
        headers={"X-API-Key": API_KEY},
    )
    assert response.status_code == 200
    assert [t.amount for t in sqlalchemy_repository.get_by_account(account.id)] == [12.5]


def test_post_invalidates_the_cached_list(
    client: TestClient, sqlalchemy_account_repository: AccountRepository
) -> None:
    account = Account("Checking", "checking", 100.0)
    sqlalchemy_account_repository.add(account)
    url = f"/accounts/{account.id}/transactions"
    body = {"amount": 1.0, "category": "Dining", "date": "2026-01-15"}
    assert client.get(url).json() == []
    assert client.get(url).json() == []
    client.post(url, json=body, headers={"X-API-Key": API_KEY}).raise_for_status()
    assert len(client.get(url).json()) == 1
