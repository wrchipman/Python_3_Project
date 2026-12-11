CREATE TABLE recipes (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    serves INTEGER NOT NULL DEFAULT 4 CHECK (serves > 0),
    minutes INTEGER NOT NULL CHECK (minutes >= 0)
);

CREATE TABLE ingredients (
    recipe_id INTEGER NOT NULL REFERENCES recipes (id),
    item TEXT NOT NULL,
    grams INTEGER NOT NULL CHECK (grams > 0)
);
