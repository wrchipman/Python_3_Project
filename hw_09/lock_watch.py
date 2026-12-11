import threading
import time
from collections.abc import Callable


def countdown(n: int) -> None:
    while n > 0:
        n -= 1


def nap(seconds: float) -> None:
    time.sleep(seconds)


def in_a_row(work: Callable[[], None]) -> float:
    start = time.perf_counter()
    work()
    work()
    return time.perf_counter() - start


def in_two_threads(work: Callable[[], None]) -> float:
    start = time.perf_counter()
    threads = [threading.Thread(target=work) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return time.perf_counter() - start


for label, work in (("countdown", lambda: countdown(20_000_000)), ("nap", lambda: nap(1.0))):
    print(f"{label} twice in a row: {in_a_row(work):.2f} s")
    print(f"{label} in two threads: {in_two_threads(work):.2f} s")

# The surprise: two countdown threads were no faster than two calls in a row.
# The GIL lets only one thread run Python bytecode at a time, so computing takes turns.
# A thread that is waiting (sleep, I/O) releases the GIL, so the two naps overlapped.
