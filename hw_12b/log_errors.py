import asyncio
from pathlib import Path

import aiofiles


async def count_errors(path: Path) -> int:
    count = 0
    async with aiofiles.open(path) as handle:
        async for line in handle:
            if line.startswith("ERROR"):
                count += 1
    return count


async def count_all(paths: list[Path]) -> dict[str, int | str]:
    results = await asyncio.gather(
        *(count_errors(path) for path in paths), return_exceptions=True
    )
    return {
        path.name: "unreadable" if isinstance(result, BaseException) else result
        for path, result in zip(paths, results, strict=True)
    }


def main() -> None:
    folder = Path(__file__).parent / "logs"
    paths = [folder / name for name in ("app.log", "web.log", "missing.log")]
    for name, count in sorted(asyncio.run(count_all(paths)).items()):
        print(f"{name}: {count}")


if __name__ == "__main__":
    main()
