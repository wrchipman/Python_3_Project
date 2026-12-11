import unittest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from bookmarks import (
    Base,
    Bookmark,
    BookmarkNotFoundError,
    BookmarkRepository,
    MemoryBookmarkRepository,
    SqlBookmarkRepository,
)


class Contract:
    """Holds the tests once. It is not a TestCase, so it never runs on its own."""

    class Tests(unittest.TestCase):
        repo: BookmarkRepository

        def test_add_then_get(self) -> None:
            bookmark = Bookmark("b1", "https://example.com")
            self.repo.add(bookmark)
            self.assertEqual(self.repo.get("b1"), bookmark)

        def test_unknown_id(self) -> None:
            with self.assertRaises(BookmarkNotFoundError):
                self.repo.get("nope")

        def test_list_all(self) -> None:
            items = [Bookmark("a", "https://a.example"), Bookmark("b", "https://b.example")]
            for item in items:
                self.repo.add(item)
            self.assertCountEqual(self.repo.list_all(), items)


class MemoryTest(Contract.Tests):
    def setUp(self) -> None:
        self.repo = MemoryBookmarkRepository()


class SqlTest(Contract.Tests):
    def setUp(self) -> None:
        engine = create_engine("sqlite://")
        self.addCleanup(engine.dispose)
        Base.metadata.create_all(engine)
        self.repo = SqlBookmarkRepository(sessionmaker(engine))


if __name__ == "__main__":
    unittest.main()
