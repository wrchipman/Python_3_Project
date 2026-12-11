import inspect
from collections.abc import Generator


def laps(names: list[str]) -> Generator[str, None, int]:
    done = 0
    for name in names:
        done += 1
        yield name
    return done


run = laps(["Ana", "Raj"])
print(inspect.getgeneratorstate(run))  # GEN_CREATED
print(next(run))  # Ana
print(inspect.getgeneratorstate(run))  # GEN_SUSPENDED
print(next(run))  # Raj
try:
    next(run)
except StopIteration as stop:
    print(stop.value)  # 2
print(inspect.getgeneratorstate(run))  # GEN_CLOSED
print(next(run, "empty"))  # empty
print(inspect.getgeneratorstate(laps(["Ana"])))  # GEN_CREATED

# Likely surprise: the third next(run) is where the return value appears, inside
# StopIteration.value; the generator is only GEN_CLOSED after that call.
