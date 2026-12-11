# Measured: slow about 4.0 s, fast about 0.5 s (see a2.out.txt).
# In the slow version the lock is held during the wait, so the other seven threads
# queue behind it and all 80 waits happen one at a time. In the fast version only the
# addition is serialised, so the eight threads' waits overlap.
import threading
import time
from collections.abc import Callable


def process_order_slow(amount: int, totals: dict[str, int], guard: threading.Lock) -> None:
    with guard:
        time.sleep(0.05)
        totals["revenue"] += amount


def process_order_fast(amount: int, totals: dict[str, int], guard: threading.Lock) -> None:
    time.sleep(0.05)
    with guard:
        totals["revenue"] += amount


def run(version: Callable[[int, dict[str, int], threading.Lock], None]) -> None:
    totals = {"revenue": 0}
    guard = threading.Lock()

    def worker() -> None:
        for _ in range(10):
            version(5, totals, guard)

    start = time.perf_counter()
    threads = [threading.Thread(target=worker) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(f"{version.__name__}: revenue {totals['revenue']}, {time.perf_counter() - start:.2f} s")


for _ in range(5):
    run(process_order_slow)
    run(process_order_fast)
