# Predictions, run 1: flags [False, True]; slow_ok does not finish; about 0.05 s.
# Predictions, run 2: flags [False, False]; slow_ok finishes; about 0.5 s.
# Compared: when quick_fail raises, the group cancels the sibling and the whole run
# ends at once. When it handles its own error, the group never sees a failure, so
# slow_ok runs to the end and the run lasts as long as the slowest task.
import asyncio
import sys
import time


async def quick_fail() -> None:
    await asyncio.sleep(0.05)
    raise ValueError("boom")


async def quick_fail_handled() -> None:
    try:
        await quick_fail()
    except ValueError:
        return None


async def slow_ok() -> str:
    await asyncio.sleep(0.5)
    return "done"


async def main(first: str) -> None:
    job = quick_fail if first == "raises" else quick_fail_handled
    start = time.perf_counter()
    try:
        async with asyncio.TaskGroup() as group:
            a = group.create_task(job())
            b = group.create_task(slow_ok())
    except* ValueError as errors:
        print("caught", errors.exceptions)
    print([a.cancelled(), b.cancelled()], f"{time.perf_counter() - start:.2f} s")


asyncio.run(main(sys.argv[1]))
