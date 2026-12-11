import sqlite3
from pathlib import Path

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript(Path(__file__).with_name("fixed_schema.sql").read_text())

INSERTS = [
    "INSERT INTO recipes (name, minutes) VALUES ('Soup', 30)",
    "INSERT INTO recipes (name, minutes) VALUES (NULL, 30)",
    "INSERT INTO recipes (name, serves, minutes) VALUES ('Stew', 0, 30)",
    "INSERT INTO ingredients (recipe_id, item, grams) VALUES (99, 'salt', 5)",
    "INSERT INTO ingredients (recipe_id, item, grams) VALUES (1, 'salt', -5)",
    "INSERT INTO ingredients (recipe_id, item, grams) VALUES (1, 'leek', 200)",
]
for sql in INSERTS:
    try:
        conn.execute(sql)
        print("ok")
    except sqlite3.IntegrityError:
        print("refused")
