import asyncio
import time

async def fetch_reading(sensor: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{sensor}:ok"

async def announce(sensor: str) -> None:
    print("polling", sensor)

async def main() -> None:
    begin = time.perf_counter()
    await announce("alpha")
    a, b, c = await asyncio.gather(
        fetch_reading("alpha", 0.4),
        fetch_reading("beta", 0.3),
        fetch_reading("gamma", 0.2),
    )
    print(a, b, c)
    print(round(time.perf_counter() - begin, 1))


asyncio.run(main())


# As written: "RuntimeWarning: coroutine 'announce' was never awaited", elapsed 0.9
# (a1_original.out.txt), and mypy --strict reports the missing await.
# Mistake 1: calling a coroutine function only makes a coroutine; it must be awaited.
# Mistake 2: awaiting one coroutine after another runs the waits in turn; start them
# together with gather.
