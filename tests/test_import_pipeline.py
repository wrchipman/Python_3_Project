"""Replaces the parse step: one file never finishes, so the real timeout and
failure handling of the pipeline run without waiting on a slow disk.
"""

import asyncio
from pathlib import Path

import pytest

from dashboard import importing
from dashboard.transaction import Transaction
from tests.fakes import InMemoryTransactionRepository


@pytest.fixture
def repository() -> InMemoryTransactionRepository:
    return InMemoryTransactionRepository()


@pytest.mark.asyncio
async def test_import_statements_async_handles_timeout(
    monkeypatch: pytest.MonkeyPatch, repository: InMemoryTransactionRepository
) -> None:
    async def parse(path: Path) -> list[Transaction]:
        if path.name == "hangs.csv":
            await asyncio.Event().wait()
        return [Transaction(1.0, "2026-01-02", "Dining", "Checking", path.name)]

    monkeypatch.setattr(importing, "parse_file", parse)
    paths = [Path("a.csv"), Path("hangs.csv"), Path("b.csv")]
    transactions, failed = await importing.import_statements_async(
        paths, repository, "acct", per_file_timeout=0.05
    )
    assert failed == [Path("hangs.csv")]
    assert [t.description for t in transactions] == ["a.csv", "b.csv"]
