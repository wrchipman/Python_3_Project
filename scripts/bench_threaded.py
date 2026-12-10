"""Compare the threaded importer with the synchronous one on data/sample/."""

import time
from pathlib import Path

from dashboard.importing import import_statements_sync, import_statements_threaded

if __name__ == "__main__":
    paths = sorted(Path("data/sample").glob("*.csv"))
    start = time.perf_counter()
    import_statements_sync(paths)
    sync_seconds = time.perf_counter() - start
    start = time.perf_counter()
    import_statements_threaded(paths)
    threaded_seconds = time.perf_counter() - start
    print(f"synchronous: {sync_seconds:.2f} s")
    print(f"threaded: {threaded_seconds:.2f} s")
    print(f"speedup: {sync_seconds / threaded_seconds:.2f}x")
