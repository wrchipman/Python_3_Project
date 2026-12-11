import asyncio


async def hold_pump(log: list[str]) -> None:
    log.append("pump on")
    try:
        await asyncio.sleep(1)
    finally:
        log.append("pump off")


async def main() -> None:
    log: list[str] = []
    task = asyncio.create_task(hold_pump(log))
    await asyncio.sleep(0.1)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("caught CancelledError")
    print(log)

    log = []
    await hold_pump(log)
    print(log)


asyncio.run(main())
