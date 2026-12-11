"""The overlap check: delay each file by 0.2 s without editing log_errors.py."""

import asyncio
import time
from pathlib import Path

import log_errors

original = log_errors.count_errors


async def delayed(path: Path) -> int:
    await asyncio.sleep(0.2)
    return await original(path)


log_errors.count_errors = delayed
start = time.perf_counter()
log_errors.main()
print(f"{time.perf_counter() - start:.1f} s for three files")
