from typing import Any, TypeVar

T = TypeVar("T")


class Book:
    def __init__(self, pages: int) -> None:
        self.pages = pages


class Novel(Book):
    def chapters(self) -> int:
        return self.pages // 20


def longest(a: Any, b: Any) -> Any:
    return a if a.pages >= b.pages else b


def pages_of(item: T) -> int:
    return item.pages
