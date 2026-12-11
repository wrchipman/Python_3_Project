import sqlite3

conn = sqlite3.connect(":memory:")
conn.executescript("""
CREATE TABLE pets (name TEXT, age INTEGER, owner TEXT);
INSERT INTO pets (name, age, owner) VALUES ('Biscuit', 3, 'Kim');
INSERT INTO pets (name, age, owner) VALUES ('Pepper', 8, NULL);
INSERT INTO pets (name, age, owner) VALUES ('Moss', 0, 'Kim');
INSERT INTO pets (name, age, owner) VALUES ('Juniper', NULL, 'Ravi');
""")


def show(number: int, sql: str) -> None:
    print(number, conn.execute(sql).fetchall())


show(1, "SELECT name FROM pets WHERE age > 2 ORDER BY name")  # Biscuit, Pepper
show(2, "SELECT name FROM pets WHERE owner = 'Kim' ORDER BY age")  # Moss, Biscuit
show(3, "SELECT name FROM pets WHERE owner = NULL")  # nothing: = NULL is never true
show(4, "SELECT name FROM pets WHERE owner IS NULL")  # Pepper
show(5, "SELECT name FROM pets WHERE age < 5 ORDER BY name")  # Biscuit, Moss; not Juniper
conn.execute("UPDATE pets SET age = age + 1 WHERE owner = 'Kim'")
show(6, "SELECT name, age FROM pets ORDER BY name")  # Biscuit 4, Juniper None, Moss 1, Pepper 8
