import asyncio

import pytest

import aquarium


@pytest.mark.asyncio
async def test_all_tanks_answer(monkeypatch: pytest.MonkeyPatch) -> None:
    async def fake(tank_id: str) -> float:
        return {"t1": 7.1, "t2": 6.9}[tank_id]

    monkeypatch.setattr(aquarium, "read_ph", fake)
    assert await aquarium.read_all(["t1", "t2"]) == ({"t1": 7.1, "t2": 6.9}, [])


@pytest.mark.asyncio
async def test_one_tank_hangs(monkeypatch: pytest.MonkeyPatch) -> None:
    async def fake(tank_id: str) -> float:
        if tank_id == "t2":
            await asyncio.sleep(10)
        return 7.1

    monkeypatch.setattr(aquarium, "read_ph", fake)
    result = await aquarium.read_all(["t1", "t2"], per_tank_timeout=0.05)
    assert result == ({"t1": 7.1}, ["t2"])
