"""The asyncio importer returns what the synchronous one does."""

import unittest
from pathlib import Path

from dashboard.importing import import_statements_async, import_statements_sync
from tests.fakes import InMemoryTransactionRepository

SAMPLES = sorted(Path("data/sample").glob("*.csv"))


class TestAsyncImporter(unittest.IsolatedAsyncioTestCase):
    @unittest.skipUnless(SAMPLES, "run scripts/make_sample_data.py first")
    async def test_async_matches_sync(self) -> None:
        transactions, failed = await import_statements_async(
            SAMPLES, InMemoryTransactionRepository(), "acct"
        )
        self.assertEqual(transactions, import_statements_sync(SAMPLES))
        self.assertEqual(failed, [])
