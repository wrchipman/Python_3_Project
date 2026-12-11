import asyncio


async def count_long_words(words: list[str], consumers: int, min_length: int) -> int:
    queue: asyncio.Queue[str | None] = asyncio.Queue(maxsize=3)
    total = 0

    async def producer() -> None:
        for word in words:
            await queue.put(word)
        for _ in range(consumers):
            await queue.put(None)

    async def consumer() -> None:
        nonlocal total
        while (word := await queue.get()) is not None:
            if len(word) >= min_length:
                total += 1

    async with asyncio.TaskGroup() as group:
        group.create_task(producer())
        for _ in range(consumers):
            group.create_task(consumer())
    return total


WORDS = ["tree", "apple", "fig", "banana", "kiwi", "cherry"]
for consumers in (2, 1, 6):
    print(consumers, asyncio.run(count_long_words(WORDS, consumers, 5)))
