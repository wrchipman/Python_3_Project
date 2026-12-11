from functools import cached_property


class ReadingList:
    def __init__(self) -> None:
        self.books: list[tuple[str, int]] = []

    @cached_property
    def total_pages(self) -> int:
        print("computing total")
        return sum(pages for _, pages in self.books)

    def add(self, title: str, pages: int) -> None:
        self.books.append((title, pages))
        self.__dict__.pop("total_pages", None)

    def remove(self, title: str) -> None:
        self.books = [b for b in self.books if b[0] != title]
        self.__dict__.pop("total_pages", None)


if __name__ == "__main__":
    shelf = ReadingList()
    shelf.add("Short", 100)
    shelf.add("Long", 250)
    print(shelf.total_pages)
    print(shelf.total_pages)
    shelf.remove("Short")
    print(shelf.total_pages)
