"""Failure, timeout, cancellation and queue behaviour of the asyncio importer."""

import asyncio
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from dashboard import importing
from dashboard.importing import import_statements_async, import_statements_queued
from dashboard.transaction import Transaction
from tests.fakes import InMemoryTransactionRepository

HEADER = "date,amount,category,account_name,description\n"


def write(directory: Path, name: str, amount: str) -> Path:
    path = directory / name
    path.write_text(HEADER + f"2025-01-02,{amount},Dining,Checking,{name}\n", encoding="utf-8")
    return path


class ImportAsyncTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        self.repository = InMemoryTransactionRepository()
        self.good = [write(self.directory, f"good{n}.csv", f"{n}.00") for n in range(1, 4)]

    def slow_down(self, slow_name: str) -> None:
        real = importing.parse_file

        async def parse(path: Path) -> list[Transaction]:
            if path.name == slow_name:
                await asyncio.sleep(10)
            return await real(path)

        patcher = mock.patch.object(importing, "parse_file", parse)
        patcher.start()
        self.addCleanup(patcher.stop)

    async def test_malformed_file_lands_in_failed(self) -> None:
        bad = write(self.directory, "bad.csv", "not-a-number")
        transactions, failed = await import_statements_async(
            [*self.good, bad], self.repository, "acct"
        )
        self.assertEqual([t.amount for t in transactions], [1.0, 2.0, 3.0])
        self.assertEqual(failed, [bad])

    async def test_slow_file_times_out(self) -> None:
        self.slow_down("good2.csv")
        transactions, failed = await import_statements_async(
            self.good, self.repository, "acct", per_file_timeout=0.5
        )
        self.assertEqual([t.amount for t in transactions], [1.0, 3.0])
        self.assertEqual(failed, [self.good[1]])

    async def test_cancel_leaves_no_partial_result(self) -> None:
        self.slow_down("good2.csv")
        task = asyncio.create_task(import_statements_async(self.good, self.repository, "acct"))
        await asyncio.sleep(0.2)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertEqual(self.repository.rows, [])

    async def test_unexpected_error_is_an_exception_group(self) -> None:
        with mock.patch.object(importing, "parse_file", side_effect=RuntimeError("bug")):
            with self.assertRaises(ExceptionGroup):
                await import_statements_async(self.good, self.repository, "acct")

    async def test_transactions_are_stamped_and_stored(self) -> None:
        transactions, _ = await import_statements_async(self.good, self.repository, "acct")
        self.assertEqual({t.account_id for t in transactions}, {"acct"})
        self.assertEqual(self.repository.rows, transactions)

    async def test_queued_matches_taskgroup(self) -> None:
        grouped, _ = await import_statements_async(self.good, self.repository, "acct")
        queued = await import_statements_queued(self.good, queue_size=1)
        self.assertEqual(sorted(queued), sorted(grouped))
