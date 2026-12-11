import asyncio

from fastapi.testclient import TestClient

from bakery import app, get_oven, settle


# test_bakery.py (flawed)
class HotOven:
    def temp(self) -> int:
        return 220


def test_oven_reading():
    app.dependency_overrides[get_oven] = lambda: HotOven()
    response = TestClient(app).get("/oven")
    assert response.json() == {"temp": 220}


async def test_settle_times_out():
    async def hung():
        await asyncio.sleep(10)

    assert await settle(hung) == "timeout"
