class PackingList:
    def __init__(self, items: list[str]) -> None:
        self._items = items
        self._position = 0

    def __iter__(self):
        return self

    def __next__(self):
        item = self._items[self._position]
        self._position += 1
        return item
