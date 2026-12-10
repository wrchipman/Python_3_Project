"""Time the asyncio importer on data/sample/."""

import asyncio
import time
from pathlib import Path

from dashboard.importing import import_statements_async

if __name__ == "__main__":
    paths = sorted(Path("data/sample").glob("*.csv"))
    start = time.perf_counter()
    transactions, failed = asyncio.run(import_statements_async(paths))
    elapsed = time.perf_counter() - start
    print(f"asyncio: {elapsed:.2f} s for {len(paths)} files, {len(failed)} failed")
