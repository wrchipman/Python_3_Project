import time
from collections.abc import Callable


def measure(job: Callable[[], object]) -> tuple[float, float]:
    wall = time.perf_counter()
    cpu = time.process_time()
    job()
    return time.perf_counter() - wall, time.process_time() - cpu


def sleeper() -> None:
    time.sleep(0.8)


def cruncher() -> None:
    sum(i * i for i in range(8_000_000))


for job in (sleeper, cruncher):
    wall, cpu = measure(job)
    waiting = max(0.0, 1 - cpu / wall)
    print(f"{job.__name__}: wall {wall:.2f} s, cpu {cpu:.2f} s, waiting {waiting:.0%}")
