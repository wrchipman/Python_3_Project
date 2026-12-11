import sqlite3
from datetime import date

SCHEMA = """
CREATE TABLE IF NOT EXISTS recipes (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    minutes INTEGER NOT NULL CHECK (minutes > 0),
    added TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ingredients (
    id TEXT PRIMARY KEY,
    recipe_id TEXT NOT NULL REFERENCES recipes (id),
    name TEXT NOT NULL,
    quantity TEXT NOT NULL
);
"""


def open_box(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def add_recipe(
    conn: sqlite3.Connection,
    recipe_id: str,
    title: str,
    minutes: int,
    added: date,
    ingredients: list[tuple[str, str]],
) -> bool:
    try:
        with conn:
            conn.execute(
                "INSERT INTO recipes (id, title, minutes, added) VALUES (?, ?, ?, ?)",
                (recipe_id, title, minutes, added.isoformat()),
            )
            conn.executemany(
                "INSERT INTO ingredients (id, recipe_id, name, quantity) VALUES (?, ?, ?, ?)",
                [
                    (f"{recipe_id}-{number}", recipe_id, name, quantity)
                    for number, (name, quantity) in enumerate(ingredients, start=1)
                ],
            )
    except sqlite3.Error:
        return False
    return True


def quickest(conn: sqlite3.Connection, max_minutes: int) -> list[str]:
    rows = conn.execute(
        "SELECT title FROM recipes WHERE minutes <= ? ORDER BY minutes", (max_minutes,)
    )
    return [str(row[0]) for row in rows]


def recipes_using(conn: sqlite3.Connection, ingredient: str) -> list[str]:
    rows = conn.execute(
        "SELECT DISTINCT recipes.title FROM recipes "
        "JOIN ingredients ON ingredients.recipe_id = recipes.id "
        "WHERE ingredients.name = ? ORDER BY recipes.title",
        (ingredient,),
    )
    return [str(row[0]) for row in rows]
