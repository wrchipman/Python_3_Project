# The original with a bad ISBN in the middle raises an ExceptionGroup holding the
# ValueError; the group cancels the two good lookups, so no titles come back at all.
import asyncio

from titles_original import fetch_title, load_all


async def load_all_safe(isbns: list[str]) -> tuple[list[str | None], list[str]]:
    async def one(isbn: str) -> str | None:
        try:
            return await fetch_title(isbn)
        except ValueError:
            return None

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(one(isbn)) for isbn in isbns]
    titles = [task.result() for task in tasks]
    failed = [isbn for isbn, title in zip(isbns, titles, strict=True) if title is None]
    return titles, failed


ISBNS = ["9781234501", "1234", "9781234502"]

try:
    asyncio.run(load_all(ISBNS))
except* ValueError as errors:
    print("original:", errors.exceptions)
print("fixed:", asyncio.run(load_all_safe(ISBNS)))
