import asyncio
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from bakery import app, get_oven, settle


class HotOven:
    def temp(self) -> int:
        return 220


@pytest.fixture
def hot_oven() -> Iterator[None]:
    app.dependency_overrides[get_oven] = lambda: HotOven()
    yield
    app.dependency_overrides.clear()


# Wrong: the override was installed and never removed. It leaked into every later test,
# which would quietly get the fake oven. A fixture removes it even when the test fails.
def test_oven_reading(hot_oven: None) -> None:
    response = TestClient(app).get("/oven")
    assert response.json() == {"temp": 220}


# Wrong: an async test with no asyncio marker is never awaited, so it cannot run. It also
# waited for the default five second limit; passing a tiny limit reaches the timeout fast.
@pytest.mark.asyncio
async def test_settle_times_out() -> None:
    async def hung() -> None:
        await asyncio.sleep(10)

    assert await settle(hung, limit=0.01) == "timeout"


def test_oven_raises_without_fake() -> None:
    with pytest.raises(RuntimeError, match="no real oven"):
        TestClient(app).get("/oven")
