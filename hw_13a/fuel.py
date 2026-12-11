import asyncio
import time


async def fetch_price(station: str, delay: float) -> float:
    await asyncio.sleep(delay)
    return 1.5


async def price_with_deadline(station: str, delay: float, limit: float) -> float | None:
    try:
        async with asyncio.timeout(limit):
            return await fetch_price(station, delay)
    except TimeoutError:
        return None


async def main() -> None:
    start = time.perf_counter()
    async with asyncio.TaskGroup() as group:
        tasks = [
            group.create_task(price_with_deadline(name, delay, 0.5))
            for name, delay in (("north", 0.1), ("east", 0.9), ("south", 0.2))
        ]
    print([task.result() for task in tasks], f"{time.perf_counter() - start:.2f} s")


asyncio.run(main())
