"""Time the asyncio importer on data/sample/."""

import asyncio
import time
from datetime import date
from pathlib import Path

from dashboard.importing import import_statements_async
from dashboard.transaction import Transaction


class NullRepository:
    """Stores nothing, so the timing stays comparable with the other importers."""

    def add(self, transaction: Transaction) -> None:
        pass

    def add_batch(self, transactions: list[Transaction]) -> None:
        pass

    def get_by_account(self, account_id: str) -> list[Transaction]:
        return []

    def get_by_date_range(self, account_id: str, start: date, end: date) -> list[Transaction]:
        return []

if __name__ == "__main__":
    paths = sorted(Path("data/sample").glob("*.csv"))
    start = time.perf_counter()
    transactions, failed = asyncio.run(
        import_statements_async(paths, NullRepository(), "benchmark")
    )
    elapsed = time.perf_counter() - start
    print(f"asyncio: {elapsed:.2f} s for {len(paths)} files, {len(failed)} failed")
