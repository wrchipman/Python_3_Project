# No lock is needed: workers only return values, and one thread (the caller) builds
# the dictionary and the list.
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

RATES = {"USD": 1.0, "EUR": 0.92, "GBP": 0.79, "JPY": 151.0}


def fetch_rate(code: str) -> float:
    time.sleep(0.2)
    return RATES[code]


def fetch_all(codes: list[str]) -> tuple[dict[str, float], list[str]]:
    found: dict[str, float] = {}
    failed: list[str] = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(fetch_rate, code): code for code in codes}
        for future in as_completed(futures):
            code = futures[future]
            try:
                found[code] = future.result()
            except KeyError:
                failed.append(code)
    return found, failed


if __name__ == "__main__":
    start = time.perf_counter()
    result = fetch_all(["USD", "EUR", "ZZZ", "GBP"])
    elapsed = time.perf_counter() - start
    print(result)
    print(result == ({"USD": 1.0, "EUR": 0.92, "GBP": 0.79}, ["ZZZ"]), f"{elapsed:.2f} s")
