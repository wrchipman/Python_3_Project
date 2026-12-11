# Timings are in a4.out.txt (this machine has 2 cores).
# 1. to_thread sped up slow_checksum, because a sleeping thread releases the GIL and
#    the waits overlap.
# 2. It did not speed up busy_checksum, because that is pure Python computing and the
#    GIL lets only one thread execute it at a time.
# 3. For slow_checksum I would pick threads (the function is blocking, so plain asyncio
#    cannot await it without a thread); for busy_checksum, processes, which each have
#    their own interpreter and can use another core.
import asyncio
import time
from collections.abc import Callable


def slow_checksum(text: str) -> int:
    time.sleep(0.2)
    return sum(map(ord, text))


def busy_checksum(text: str) -> int:
    total = 0
    for _ in range(5_000_000):
        total += len(text)
    return total


async def together(work: Callable[[str], int]) -> None:
    async with asyncio.TaskGroup() as group:
        for _ in range(8):
            group.create_task(asyncio.to_thread(work, "hello"))


for work in (slow_checksum, busy_checksum):
    start = time.perf_counter()
    for _ in range(8):
        work("hello")
    print(f"{work.__name__} in a loop: {time.perf_counter() - start:.2f} s")
    start = time.perf_counter()
    asyncio.run(together(work))
    print(f"{work.__name__} with to_thread: {time.perf_counter() - start:.2f} s")
