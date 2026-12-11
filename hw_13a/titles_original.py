import asyncio

async def fetch_title(isbn: str) -> str:
    await asyncio.sleep(0.05)
    if not isbn.startswith("978"):
        raise ValueError(f"bad isbn {isbn}")
    return f"Title {isbn[-3:]}"

async def load_all(isbns: list[str]) -> list[str]:
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(fetch_title(i)) for i in isbns]
    return [t.result() for t in tasks]
