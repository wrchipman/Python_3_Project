from typing import Callable, TypeVar

T = TypeVar("T")
U = TypeVar("U")


# Any in and out threw the element type away, so the caller got no checking.
def last_entry(entries: list[T]) -> T:
    return entries[-1]


# The result holds what convert returns (U), not the input type (T).
def convert_all(entries: list[T], convert: Callable[[T], U]) -> list[U]:
    return [convert(entry) for entry in entries]
