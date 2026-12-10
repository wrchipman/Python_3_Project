CREATE TABLE IF NOT EXISTS accounts (
    id TEXT NOT NULL PRIMARY KEY,
    type TEXT NOT NULL CHECK (type IN ('checking', 'savings', 'credit')),
    name TEXT NOT NULL,
    balance REAL NOT NULL,
    interest_rate REAL,  -- savings only
    credit_limit REAL    -- credit only
);

CREATE TABLE IF NOT EXISTS categories (
    name TEXT NOT NULL PRIMARY KEY,
    type TEXT  -- NULL for a category created from a transaction
);

CREATE TABLE IF NOT EXISTS transactions (
    id TEXT NOT NULL PRIMARY KEY,
    account_id TEXT NOT NULL REFERENCES accounts (id),
    account_name TEXT NOT NULL,
    -- Transaction holds amount as a float, so it is stored as REAL with no conversion.
    -- The CHECK deliberately repeats the ValidatedAmount descriptor's check in
    -- Python: defense in depth.
    amount REAL NOT NULL CHECK (amount >= 0),
    category TEXT NOT NULL REFERENCES categories (name),
    date TEXT NOT NULL,  -- ISO 8601
    description TEXT NOT NULL
);
