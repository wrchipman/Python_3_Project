"""verify_api_key."""

import asyncio

import pytest
from fastapi import HTTPException

from dashboard.api.dependencies import verify_api_key


@pytest.fixture(autouse=True)
def api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DASHBOARD_API_KEY", "test-only-value")


def test_right_key() -> None:
    asyncio.run(verify_api_key("test-only-value"))


@pytest.mark.parametrize("key", ["wrong", "clé"])
def test_wrong_and_non_ascii_keys(key: str) -> None:
    with pytest.raises(HTTPException) as caught:
        asyncio.run(verify_api_key(key))
    assert caught.value.status_code == 403
