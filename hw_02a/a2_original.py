from typing import Any, Callable, TypeVar

T = TypeVar("T")
U = TypeVar("U")


def last_entry(entries: list[Any]) -> Any:
    return entries[-1]


def convert_all(entries: list[T], convert: Callable[[T], U]) -> list[T]:
    return [convert(entry) for entry in entries]
