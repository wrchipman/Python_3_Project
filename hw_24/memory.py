import tracemalloc
from collections.abc import Iterator


def load_weights(n: int) -> list[float]:
    return [150.0 + i % 90 for i in range(n)]


def stream_weights(n: int) -> Iterator[float]:
    for i in range(n):
        yield 150.0 + i % 90


CACHE: dict[int, list[float]] = {}


def remember_weight(key: int) -> list[float]:
    if key not in CACHE:
        CACHE[key] = [float(i) for i in range(1000)]
    return CACHE[key]


def peak_kib(work: object, n: int) -> float:
    tracemalloc.start()
    sum(work(n))  # type: ignore[operator]
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak / 1024


for work in (load_weights, stream_weights):
    for n in (100_000, 200_000):
        print(f"{work.__name__:15} n={n:7} peak {peak_kib(work, n):10.1f} KiB")

tracemalloc.start()
before = tracemalloc.take_snapshot()
for key in range(2000):
    remember_weight(key)
top = tracemalloc.take_snapshot().compare_to(before, "lineno")[0]
frame = top.traceback[0]
with open(__file__) as handle:
    source = handle.read().splitlines()[frame.lineno - 1].strip()
print(f"top growth: line {frame.lineno}: {source}  (+{top.size_diff / 1024 / 1024:.1f} MiB)")
