import asyncio
import time

async def read_meter(meter: str) -> float:
    await asyncio.sleep(0.5)
    return float(len(meter))

async def blink() -> None:
    for _ in range(6):
        print("blink", round(time.perf_counter() - START, 1))
        await asyncio.sleep(0.25)

async def checksum(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
    return total


async def main() -> None:
    lamp = asyncio.create_task(blink())
    print("checksum", await checksum(30_000_000), "done at", round(time.perf_counter() - START, 1))
    readings = await asyncio.gather(
        read_meter("a1"), read_meter("b22"), read_meter("c333")
    )
    await lamp
    print(readings, round(time.perf_counter() - START, 1))

START = time.perf_counter()
asyncio.run(main())
