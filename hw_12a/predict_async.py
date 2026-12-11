import asyncio


async def step(label: str, delay: float, fail: bool = False) -> str:
    print("start", label)
    await asyncio.sleep(delay)
    if fail:
        raise RuntimeError(label)
    print("end", label)
    return label


async def one() -> None:
    task = asyncio.create_task(step("t", 0.2))
    print("main continues")
    print(await step("c", 0.1))
    print(await task)


async def two() -> None:
    out = await asyncio.gather(
        step("p", 0.3), step("q", 0.1, True), step("r", 0.2),
        return_exceptions=True,
    )
    print(out)


async def two_modified() -> None:
    try:
        await asyncio.gather(step("p", 0.3), step("q", 0.1, True), step("r", 0.2))
    except RuntimeError as exc:
        print("caught", exc)
    await asyncio.sleep(0.5)


for number, coroutine in enumerate((one, two, two_modified)):
    print(f"--- {coroutine.__name__}")
    asyncio.run(coroutine())
