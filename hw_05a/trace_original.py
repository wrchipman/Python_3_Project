import inspect
from collections.abc import Generator

def laps(names: list[str]) -> Generator[str, None, int]:
    done = 0
    for name in names:
        done += 1
        yield name
    return done

run = laps(["Ana", "Raj"])
print(inspect.getgeneratorstate(run))
print(next(run))
print(inspect.getgeneratorstate(run))
print(next(run))
try:
    next(run)
except StopIteration as stop:
    print(stop.value)
print(inspect.getgeneratorstate(run))
print(next(run, "empty"))
