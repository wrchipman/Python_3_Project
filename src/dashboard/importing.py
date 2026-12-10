"""Importing transaction statement files."""

import asyncio
import csv
import io
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
from typing import Final, TypedDict

import aiofiles

from dashboard.transaction import Transaction

SIMULATED_FILE_LATENCY: Final = 0.05


class RawImportRow(TypedDict):
    """One row of a transactions CSV file, before validation."""

    date: str
    amount: str
    category: str
    account_name: str
    description: str


def _read_statement(file_path: Path) -> str:
    """Read one statement file, simulating a slow source."""
    time.sleep(SIMULATED_FILE_LATENCY)
    return file_path.read_text(encoding="utf-8")


def _parse_statement(text: str) -> list[Transaction]:
    """Turn the text of one CSV statement into validated transactions."""
    rows = [
        RawImportRow(
            date=row["date"],
            amount=row["amount"],
            category=row["category"],
            account_name=row["account_name"],
            description=row["description"],
        )
        for row in csv.DictReader(io.StringIO(text, newline=""))
    ]
    return [Transaction.from_dict(dict(row)) for row in rows]


def import_statements_sync(file_paths: list[Path]) -> list[Transaction]:
    """Return every Transaction from every file, in file order."""
    transactions: list[Transaction] = []
    for file_path in file_paths:
        transactions.extend(_parse_statement(_read_statement(file_path)))
    return transactions


class ImportStats:
    """Row count shared by the worker threads of one import."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.rows_processed: int = 0

    def increment(self, count: int) -> None:
        with self._lock:
            current = self.rows_processed
            time.sleep(0)
            self.rows_processed = current + count


def import_statements_threaded(file_paths: list[Path], max_workers: int = 4) -> list[Transaction]:
    """Read and parse the files on a thread pool; results keep the file order."""
    stats = ImportStats()
    # The waits overlap; the parsing takes turns. datetime.strptime has an
    # internal lock, and threads fighting over it on several cores are far
    # slower than running one after another.
    parse_lock = threading.Lock()

    def parse_one(file_path: Path) -> list[Transaction]:
        text = _read_statement(file_path)
        with parse_lock:
            transactions = _parse_statement(text)
        stats.increment(len(transactions))
        return transactions

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return [t for transactions in pool.map(parse_one, file_paths) for t in transactions]


def _parse_file_worker(file_path: Path) -> list[Transaction]:
    """Runs in a worker process - must accept/return only picklable data."""
    return _parse_statement(_read_statement(file_path))


def import_statements_multiprocess(
    file_paths: list[Path], max_workers: int = 4
) -> list[Transaction]:
    """Parse one file per job on a process pool; results keep the file order."""
    with ProcessPoolExecutor(max_workers=max_workers) as pool:
        return [t for part in pool.map(_parse_file_worker, file_paths) for t in part]


async def parse_file(path: Path) -> list[Transaction]:
    """Read and parse one statement file without blocking the event loop on I/O."""
    await asyncio.sleep(SIMULATED_FILE_LATENCY)
    async with aiofiles.open(path, encoding="utf-8") as f:
        text = await f.read()
    return _parse_statement(text)


async def import_statements_async(file_paths: list[Path]) -> list[Transaction]:
    """Parse every file concurrently; results keep the file order."""
    results = await asyncio.gather(*(parse_file(p) for p in file_paths))
    return [t for part in results for t in part]
