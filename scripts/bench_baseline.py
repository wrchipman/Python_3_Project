"""Time the synchronous importer on data/sample/."""

import time
from pathlib import Path

from dashboard.importing import import_statements_sync


def run_baseline_import(file_paths: list[Path]) -> float:
    """Times import_statements_sync; returns elapsed seconds."""
    start = time.perf_counter()
    import_statements_sync(file_paths)
    return time.perf_counter() - start


if __name__ == "__main__":
    paths = sorted(Path("data/sample").glob("*.csv"))
    print(f"baseline: {run_baseline_import(paths):.2f} s for {len(paths)} files")
