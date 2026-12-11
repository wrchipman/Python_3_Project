"""A generator that returns a count, reached through yield from."""

from collections.abc import Generator, Iterable
from typing import TypeVar

T = TypeVar("T")
R = TypeVar("R")


def valid_readings(readings: Iterable[float | None]) -> Generator[float, None, int]:
    skipped = 0
    for reading in readings:
        if reading is None:
            skipped += 1
        else:
            yield reading
    return skipped


def report_readings(readings: Iterable[float | None]) -> Generator[float, None, str]:
    skipped = yield from valid_readings(readings)
    return f"{skipped} readings skipped"


def drain(gen: Generator[T, None, R]) -> tuple[list[T], R]:
    items: list[T] = []
    while True:
        try:
            items.append(next(gen))
        except StopIteration as stop:
            return items, stop.value


if __name__ == "__main__":
    data = [20.5, None, 21.0, None, None]
    print(drain(valid_readings(data)))
    print(drain(report_readings(data)))
    print(drain(report_readings([1.0])))
