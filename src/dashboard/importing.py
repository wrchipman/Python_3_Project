"""Importing transaction statement files."""

import asyncio
import csv
import io
import logging
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
from typing import Final, TypedDict

import aiofiles

from dashboard.exceptions import FileLoadError
from dashboard.repository import TransactionRepository
from dashboard.transaction import Transaction

SIMULATED_FILE_LATENCY: Final = 0.05
logger = logging.getLogger(__name__)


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


def _parse_rows(text: str) -> list[RawImportRow]:
    """Split the text of one CSV statement into rows."""
    return [
        RawImportRow(
            date=row["date"],
            amount=row["amount"],
            category=row["category"],
            account_name=row["account_name"],
            description=row["description"],
        )
        for row in csv.DictReader(io.StringIO(text, newline=""))
    ]


def _parse_statement(text: str) -> list[Transaction]:
    """Turn the text of one CSV statement into validated transactions."""
    return [Transaction.from_dict(dict(row)) for row in _parse_rows(text)]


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
    """Read and parse the files on a thread pool; results keep the file order.

    Superseded by import_statements_async. Kept for comparison.
    """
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
    """Parse one file per job on a process pool; results keep the file order.

    Superseded by import_statements_async. Kept for comparison.
    """
    with ProcessPoolExecutor(max_workers=max_workers) as pool:
        return [t for part in pool.map(_parse_file_worker, file_paths) for t in part]


async def _read_statement_async(path: Path) -> str:
    """Read one statement file, simulating a slow source."""
    await asyncio.sleep(SIMULATED_FILE_LATENCY)
    async with aiofiles.open(path, encoding="utf-8") as f:
        return await f.read()


async def parse_file(path: Path) -> list[Transaction]:
    """Read and parse one statement file without blocking the event loop on I/O."""
    return _parse_statement(await _read_statement_async(path))


async def import_statements_async(
    file_paths: list[Path],
    repository: TransactionRepository,
    account_id: str,
    per_file_timeout: float = 5.0,
) -> tuple[list[Transaction], list[Path]]:
    """Returns (successful transactions, failed file paths).

    A file that is malformed, unreadable or slower than per_file_timeout
    goes into the failed list and its siblings carry on. Anything else is
    a bug: it is logged and the ExceptionGroup is raised again, because a
    partial result would hide it.
    """

    async def load(path: Path) -> list[Transaction] | None:
        try:
            async with asyncio.timeout(per_file_timeout):
                return await parse_file(path)
        except (FileLoadError, KeyError, ValueError, OSError):  # includes TimeoutError
            logger.warning("import failed for %s", path, exc_info=True)
            return None

    try:
        async with asyncio.TaskGroup() as group:
            tasks = [group.create_task(load(path)) for path in file_paths]
    except* Exception as errors:
        logger.error("unexpected import errors: %s", errors.exceptions)
        raise

    transactions: list[Transaction] = []
    failed: list[Path] = []
    for path, task in zip(file_paths, tasks, strict=True):
        part = task.result()
        if part is None:
            failed.append(path)
        else:
            transactions.extend(part)
    for transaction in transactions:
        transaction.account_id = account_id
    await asyncio.to_thread(repository.add_batch, transactions)
    return transactions, failed


async def import_statements_queued(
    file_paths: list[Path], queue_size: int = 100
) -> list[Transaction]:
    """Producer and consumer around a bounded queue; None marks the end."""
    queue: asyncio.Queue[RawImportRow | None] = asyncio.Queue(maxsize=queue_size)
    transactions: list[Transaction] = []

    async def produce() -> None:
        for path in file_paths:
            for row in _parse_rows(await _read_statement_async(path)):
                await queue.put(row)
        await queue.put(None)

    async def consume() -> None:
        while (row := await queue.get()) is not None:
            transactions.append(Transaction.from_dict(dict(row)))

    async with asyncio.TaskGroup() as group:
        group.create_task(produce())
        group.create_task(consume())
    return transactions
