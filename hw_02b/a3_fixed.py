from typing import TypeVar


class Book:
    def __init__(self, pages: int) -> None:
        self.pages = pages


class Novel(Book):
    def chapters(self) -> int:
        return self.pages // 20


B = TypeVar("B", bound=Book)


# Any lost the fact that you get back the same kind of book you passed in.
def longest(a: B, b: B) -> B:
    return a if a.pages >= b.pages else b


# An unbounded T promises nothing, so mypy could not know item has pages.
def pages_of(item: Book) -> int:
    return item.pages
