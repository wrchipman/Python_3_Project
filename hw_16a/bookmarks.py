from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

from sqlalchemy import select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class BookmarkModel(Base):
    __tablename__ = "bookmarks"
    bookmark_id: Mapped[str] = mapped_column(primary_key=True)
    url: Mapped[str]


@dataclass(frozen=True)
class Bookmark:
    bookmark_id: str
    url: str


class BookmarkNotFoundError(Exception):
    pass


class BookmarkRepository(Protocol):
    def add(self, bookmark: Bookmark) -> None: ...

    def get(self, bookmark_id: str) -> Bookmark: ...

    def list_all(self) -> list[Bookmark]: ...


class MemoryBookmarkRepository:
    def __init__(self) -> None:
        self._items: dict[str, Bookmark] = {}

    def add(self, bookmark: Bookmark) -> None:
        self._items[bookmark.bookmark_id] = bookmark

    def get(self, bookmark_id: str) -> Bookmark:
        try:
            return self._items[bookmark_id]
        except KeyError:
            raise BookmarkNotFoundError(bookmark_id) from None

    def list_all(self) -> list[Bookmark]:
        return list(self._items.values())


class SqlBookmarkRepository:
    def __init__(self, make_session: Callable[[], Session]) -> None:
        self._make_session = make_session

    def add(self, bookmark: Bookmark) -> None:
        with self._make_session() as session, session.begin():
            session.add(BookmarkModel(bookmark_id=bookmark.bookmark_id, url=bookmark.url))

    def get(self, bookmark_id: str) -> Bookmark:
        with self._make_session() as session:
            row = session.get(BookmarkModel, bookmark_id)
            if row is None:
                raise BookmarkNotFoundError(bookmark_id)
            return Bookmark(row.bookmark_id, row.url)

    def list_all(self) -> list[Bookmark]:
        with self._make_session() as session:
            rows = session.scalars(select(BookmarkModel))
            return [Bookmark(row.bookmark_id, row.url) for row in rows]
