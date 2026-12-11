# run_one_by_one is as slow as run_in_turn because each join waits for that thread to
# finish before the next one starts, so the waits never overlap.
import threading
import time

NAMES = ["ada", "grace", "linus", "guido", "barbara", "ken"]


def lookup(name: str, results: dict[str, int]) -> None:
    time.sleep(0.3)
    results[name] = len(name)


def run_in_turn(names: list[str]) -> dict[str, int]:
    results: dict[str, int] = {}
    for name in names:
        lookup(name, results)
    return results


def run_overlapped(names: list[str]) -> dict[str, int]:
    results: dict[str, int] = {}
    threads = [threading.Thread(target=lookup, args=(name, results)) for name in names]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return results


def run_one_by_one(names: list[str]) -> dict[str, int]:
    results: dict[str, int] = {}
    for name in names:
        thread = threading.Thread(target=lookup, args=(name, results))
        thread.start()
        thread.join()
    return results


for run in (run_in_turn, run_overlapped, run_one_by_one):
    start = time.perf_counter()
    found = run(NAMES)
    print(f"{run.__name__}: {time.perf_counter() - start:.2f} s {dict(sorted(found.items()))}")
