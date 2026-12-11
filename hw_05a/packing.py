"""A packing list that can be looped over any number of times."""

from collections.abc import Iterator


class PackingCursor:
    """One pass over the items; the position lives here."""

    def __init__(self, items: list[str]) -> None:
        self._items = items
        self._position = 0

    def __iter__(self) -> Iterator[str]:
        return self

    def __next__(self) -> str:
        if self._position >= len(self._items):
            raise StopIteration
        item = self._items[self._position]
        self._position += 1
        return item


class PackingList:
    def __init__(self, items: list[str]) -> None:
        self._items = items

    def __iter__(self) -> Iterator[str]:
        return PackingCursor(self._items)
