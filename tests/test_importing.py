"""Tests for the statement importers."""

import threading
from pathlib import Path

import pytest

from dashboard.importing import (
    ImportStats,
    import_statements_multiprocess,
    import_statements_sync,
    import_statements_threaded,
)

SAMPLES = sorted(Path("data/sample").glob("*.csv"))


@pytest.mark.skipif(not SAMPLES, reason="run scripts/make_sample_data.py first")
def test_threaded_matches_sync() -> None:
    assert import_statements_threaded(SAMPLES) == import_statements_sync(SAMPLES)


def test_increment_is_thread_safe() -> None:
    stats = ImportStats()

    def work() -> None:
        for _ in range(1000):
            stats.increment(1)

    threads = [threading.Thread(target=work) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert stats.rows_processed == 8000


@pytest.mark.skipif(not SAMPLES, reason="run scripts/make_sample_data.py first")
def test_multiprocess_matches_sync() -> None:
    assert import_statements_multiprocess(SAMPLES) == import_statements_sync(SAMPLES)
