import asyncio
import time

async def fetch_reading(sensor: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{sensor}:ok"

async def announce(sensor: str) -> None:
    print("polling", sensor)

async def main() -> None:
    begin = time.perf_counter()
    announce("alpha")
    a = await fetch_reading("alpha", 0.4)
    b = await fetch_reading("beta", 0.3)
    c = await fetch_reading("gamma", 0.2)
    print(a, b, c)
    print(round(time.perf_counter() - begin, 1))

asyncio.run(main())
