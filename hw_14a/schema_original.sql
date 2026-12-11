CREATE TABLE recipes (
    name TEXT,
    serves INTEGER,
    minutes TEXT
);
CREATE TABLE ingredients (
    recipe TEXT,
    item TEXT,
    grams INTEGER
);
