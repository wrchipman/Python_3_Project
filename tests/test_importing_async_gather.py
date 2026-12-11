"""The asyncio importer returns what the synchronous one does."""

import asyncio
from pathlib import Path

import pytest

from dashboard.importing import import_statements_async, import_statements_sync
from tests.fakes import InMemoryTransactionRepository

SAMPLES = sorted(Path("data/sample").glob("*.csv"))


@pytest.mark.skipif(not SAMPLES, reason="run scripts/make_sample_data.py first")
def test_async_matches_sync() -> None:
    async def run() -> None:
        transactions, failed = await import_statements_async(
            SAMPLES, InMemoryTransactionRepository(), "acct"
        )
        assert transactions == import_statements_sync(SAMPLES)
        assert failed == []
    asyncio.run(run())
