import asyncio


async def read_ph(tank_id: str) -> float:
    await asyncio.sleep(0.05)  # stands in for a slow sensor
    return 7.0


async def read_all(
    tank_ids: list[str], per_tank_timeout: float = 2.0
) -> tuple[dict[str, float], list[str]]:
    readings: dict[str, float] = {}
    failed: list[str] = []

    async def one(tank_id: str) -> None:
        try:
            async with asyncio.timeout(per_tank_timeout):
                readings[tank_id] = await read_ph(tank_id)
        except TimeoutError:
            failed.append(tank_id)

    async with asyncio.TaskGroup() as group:
        for tank_id in tank_ids:
            group.create_task(one(tank_id))
    return readings, failed
