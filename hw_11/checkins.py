# Unlocked totals from five real runs are in a2_unlocked.out.txt; all fall short of
# 100000 because "value += 1" is a read, an add and a write.
import sys
from multiprocessing import Process, Value


def check_in(visitors, arrivals):
    for _ in range(arrivals):
        visitors.value += 1


def check_in_locked(visitors, arrivals):
    for _ in range(arrivals):
        with visitors.get_lock():
            visitors.value += 1


def run(target):
    visitors = Value("i", 0)
    desks = [Process(target=target, args=(visitors, 25_000)) for _ in range(4)]
    for desk in desks:
        desk.start()
    for desk in desks:
        desk.join()
    if any(desk.exitcode != 0 for desk in desks):
        print("a check-in process failed:", [desk.exitcode for desk in desks])
    print(visitors.value)


if __name__ == "__main__":
    target = check_in_locked if sys.argv[1] == "locked" else check_in
    for _ in range(5):
        run(target)
