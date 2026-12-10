"""Time the multiprocessing importer on data/sample/."""

import time
from pathlib import Path

from dashboard.importing import import_statements_multiprocess

if __name__ == "__main__":
    paths = sorted(Path("data/sample").glob("*.csv"))
    start = time.perf_counter()
    import_statements_multiprocess(paths)
    elapsed = time.perf_counter() - start
    print(f"multiprocess: {elapsed:.2f} s for {len(paths)} files")
