from collections.abc import Callable
from functools import singledispatch, wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")
D = TypeVar("D")


@singledispatch
def describe(value: object) -> str:
    return "something else"


@describe.register
def _(value: int) -> str:
    return "whole number"


@describe.register
def _(value: str) -> str:
    return "text"


@describe.register
def _(value: list) -> str:  # type: ignore[type-arg]
    return f"list of {len(value)}"


# bool is a subclass of int; its own registration is more specific and wins.
@describe.register
def _(value: bool) -> str:
    return "yes or no"


def fallback(default: D) -> Callable[[Callable[P, R]], Callable[P, R | D]]:
    def decorate(func: Callable[P, R]) -> Callable[P, R | D]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | D:
            try:
                return func(*args, **kwargs)
            except Exception:
                return default

        return wrapper

    return decorate


@fallback(0.0)
def divide(a: float, b: float) -> float:
    return a / b


if __name__ == "__main__":
    print(describe(True), "|", describe(3), "|", describe("a"), "|", describe([1, 2]), "|",
          describe(3.5))
    print(divide(6, 3), divide(1, 0))
