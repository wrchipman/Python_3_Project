class SqlRecipeRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def get(self, recipe_id: str) -> Recipe:
        return self._session.get(RecipeModel, recipe_id)

    def list_all(self) -> list[Recipe]:
        return list(self._session.scalars(select(RecipeModel)))
