from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass


class RecipeModel(Base):
    __tablename__ = "recipes"
    recipe_id: Mapped[str] = mapped_column(primary_key=True)
    title: Mapped[str]


@dataclass(frozen=True)
class Recipe:
    recipe_id: str
    title: str


class RecipeNotFoundError(Exception):
    pass


class RecipeRepository(Protocol):
    def get(self, recipe_id: str) -> Recipe: ...

    def list_all(self) -> list[Recipe]: ...


def _to_recipe(row: RecipeModel) -> Recipe:
    return Recipe(row.recipe_id, row.title)


# Flaw 1: it held one session for its whole life instead of one short session per method.
# Flaw 2: it handed out RecipeModel objects, which are tied to that session, not Recipes.
# Flaw 3: a missing id returned None where the contract needs RecipeNotFoundError.
class SqlRecipeRepository:
    def __init__(self, make_session: Callable[[], Session]) -> None:
        self._make_session = make_session

    def get(self, recipe_id: str) -> Recipe:
        with self._make_session() as session:
            row = session.get(RecipeModel, recipe_id)
            if row is None:
                raise RecipeNotFoundError(recipe_id)
            return _to_recipe(row)

    def list_all(self) -> list[Recipe]:
        with self._make_session() as session:
            return [_to_recipe(row) for row in session.scalars(select(RecipeModel))]


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
make_session = sessionmaker(engine)
recipes: RecipeRepository = SqlRecipeRepository(make_session)

if __name__ == "__main__":
    with make_session() as session:
        session.add(RecipeModel(recipe_id="r1", title="Soup"))
        session.commit()
    print(recipes.get("r1") == Recipe("r1", "Soup"))
    try:
        recipes.get("nope")
    except RecipeNotFoundError as exc:
        print("RecipeNotFoundError:", exc)
    print(recipes.list_all())
