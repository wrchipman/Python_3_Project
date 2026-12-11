# Predicted (12 jobs of 0.25 s, rounds x 0.25): 1 -> 3.00 s, 3 -> 1.00 s,
# 4 -> 0.75 s, 12 -> 0.25 s. Measured values are in a3.out.txt and match.
# 24 workers is no faster than 12: there are only 12 jobs, they already all wait at
# once, and the extra workers have nothing to take.
import time
from concurrent.futures import ThreadPoolExecutor


def nap(n: int) -> int:
    time.sleep(0.25)
    return n


for workers in (1, 3, 4, 12, 24):
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(nap, range(12)))
    print(f"max_workers={workers}: {time.perf_counter() - start:.2f} s")
