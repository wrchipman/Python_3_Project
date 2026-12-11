import random
from collections import deque


def hit_rate(requests: list[str], max_entries: int) -> float:
    if max_entries < 1:
        raise ValueError("max_entries must be at least 1")
    cache: set[str] = set()
    order: deque[str] = deque()
    hits = misses = 0
    for key in requests:
        if key in cache:
            hits += 1
            continue
        misses += 1
        if len(cache) == max_entries:
            cache.remove(order.popleft())
        cache.add(key)
        order.append(key)
    assert hits + misses == len(requests)
    return hits / len(requests) if requests else 0.0


if __name__ == "__main__":
    print(round(hit_rate(["a", "b", "a", "c", "b", "a"], 2), 4))
    rng = random.Random(42)
    keys = [f"k{i}" for i in range(100)]
    uniform = rng.choices(keys, k=5000)
    popular = rng.choices(keys, weights=[1 / (i + 1) for i in range(100)], k=5000)
    print("size  uniform  popular")
    for size in (1, 2, 5, 10, 20, 50):
        print(f"{size:4}  {hit_rate(uniform, size):7.3f}  {hit_rate(popular, size):7.3f}")
    try:
        hit_rate(["a"], 0)
    except ValueError as exc:
        print("ValueError:", exc)
