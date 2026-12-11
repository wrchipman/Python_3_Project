"""Move books and reviews from JSON into repositories; safe to run twice."""

import json
from pathlib import Path
from typing import Any

Record = dict[str, Any]


class BookRepository:
    def __init__(self) -> None:
        self._books: dict[str, Record] = {}

    def add(self, book: Record) -> None:
        self._books[book["id"]] = book

    def get(self, book_id: str) -> Record | None:
        return self._books.get(book_id)


class ReviewRepository:
    def __init__(self) -> None:
        self._reviews: dict[str, list[Record]] = {}

    def add_batch(self, reviews: list[Record]) -> None:
        for review in reviews:
            self._reviews.setdefault(review["book_id"], []).append(review)

    def list_for_book(self, book_id: str) -> list[Record]:
        return list(self._reviews.get(book_id, []))


def migrate(
    books: list[Record],
    reviews: list[Record],
    book_repo: BookRepository,
    review_repo: ReviewRepository,
) -> list[str]:
    for book in books:
        if book_repo.get(book["id"]) is None:
            book_repo.add(book)
    mismatched = []
    for book in books:
        wanted = [r for r in reviews if r["book_id"] == book["id"]]
        if wanted and not review_repo.list_for_book(book["id"]):
            review_repo.add_batch(wanted)
        if len(review_repo.list_for_book(book["id"])) != len(wanted):
            mismatched.append(book["id"])
    return mismatched


def counts(books: list[Record], review_repo: ReviewRepository) -> list[int]:
    return [len(review_repo.list_for_book(book["id"])) for book in books]


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("books.json").read_text())
    books, reviews = data["books"], data["reviews"]

    book_repo, review_repo = BookRepository(), ReviewRepository()
    for run in (1, 2):
        print(f"run {run}:", migrate(books, reviews, book_repo, review_repo),
              counts(books, review_repo))

    book_repo, review_repo = BookRepository(), ReviewRepository()
    review_repo.add_batch([reviews[0]])
    print("pre-loaded:", migrate(books, reviews, book_repo, review_repo),
          counts(books, review_repo))
