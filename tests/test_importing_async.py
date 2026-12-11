"""Failure, timeout, cancellation and queue behaviour of the asyncio importer."""

import asyncio
from pathlib import Path

import pytest

from dashboard import importing
from dashboard.importing import import_statements_async, import_statements_queued
from dashboard.transaction import Transaction
from tests.fakes import InMemoryTransactionRepository

HEADER = "date,amount,category,account_name,description\n"


def write(directory: Path, name: str, amount: str) -> Path:
    path = directory / name
    path.write_text(HEADER + f"2025-01-02,{amount},Dining,Checking,{name}\n", encoding="utf-8")
    return path


@pytest.fixture
def good(tmp_path: Path) -> list[Path]:
    return [write(tmp_path, f"good{n}.csv", f"{n}.00") for n in range(1, 4)]


@pytest.fixture
def repository() -> InMemoryTransactionRepository:
    return InMemoryTransactionRepository()


def slow_down(monkeypatch: pytest.MonkeyPatch, slow_name: str) -> None:
    real = importing.parse_file

    async def parse(path: Path) -> list[Transaction]:
        if path.name == slow_name:
            await asyncio.sleep(10)
        return await real(path)

    monkeypatch.setattr(importing, "parse_file", parse)


def test_malformed_file_lands_in_failed(
    tmp_path: Path, good: list[Path], repository: InMemoryTransactionRepository
) -> None:
    bad = write(tmp_path, "bad.csv", "not-a-number")
    transactions, failed = asyncio.run(
        import_statements_async([*good, bad], repository, "acct")
    )
    assert [t.amount for t in transactions] == [1.0, 2.0, 3.0]
    assert failed == [bad]


def test_slow_file_times_out(
    monkeypatch: pytest.MonkeyPatch, good: list[Path], repository: InMemoryTransactionRepository
) -> None:
    slow_down(monkeypatch, "good2.csv")
    transactions, failed = asyncio.run(
        import_statements_async(good, repository, "acct", per_file_timeout=0.5)
    )
    assert [t.amount for t in transactions] == [1.0, 3.0]
    assert failed == [good[1]]


def test_cancel_leaves_no_partial_result(
    monkeypatch: pytest.MonkeyPatch, good: list[Path], repository: InMemoryTransactionRepository
) -> None:
    slow_down(monkeypatch, "good2.csv")

    async def run() -> None:
        task = asyncio.create_task(import_statements_async(good, repository, "acct"))
        await asyncio.sleep(0.2)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task

    asyncio.run(run())
    assert repository.rows == []


def test_unexpected_error_is_an_exception_group(
    monkeypatch: pytest.MonkeyPatch, good: list[Path], repository: InMemoryTransactionRepository
) -> None:
    async def broken(path: Path) -> list[Transaction]:
        raise RuntimeError("bug")

    monkeypatch.setattr(importing, "parse_file", broken)
    with pytest.raises(ExceptionGroup):
        asyncio.run(import_statements_async(good, repository, "acct"))


def test_transactions_are_stamped_and_stored(
    good: list[Path], repository: InMemoryTransactionRepository
) -> None:
    transactions, _ = asyncio.run(import_statements_async(good, repository, "acct"))
    assert {t.account_id for t in transactions} == {"acct"}
    assert repository.rows == transactions


def test_queued_matches_taskgroup(
    good: list[Path], repository: InMemoryTransactionRepository
) -> None:
    grouped, _ = asyncio.run(import_statements_async(good, repository, "acct"))
    queued = asyncio.run(import_statements_queued(good, queue_size=1))
    assert sorted(queued) == sorted(grouped)
