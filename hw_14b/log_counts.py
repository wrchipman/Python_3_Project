import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE log (t TEXT PRIMARY KEY, v INTEGER NOT NULL CHECK (v >= 0))")


def count(step: int) -> None:
    print(step, conn.execute("SELECT COUNT(*) FROM log").fetchone()[0])


# Prediction 1: 1 row.
conn.execute("INSERT INTO log VALUES ('09:00', 5)")
conn.commit()
count(1)

# Prediction 2: 1 row; the rollback discards the uncommitted insert.
conn.execute("INSERT INTO log VALUES ('09:05', 7)")
conn.rollback()
count(2)

# Prediction 3: 1 row; the failed block rolls back both inserts, including the good one.
try:
    with conn:
        conn.execute("INSERT INTO log VALUES ('09:10', 9)")
        conn.execute("INSERT INTO log VALUES ('09:15', -1)")
except sqlite3.IntegrityError as exc:
    print("IntegrityError:", exc)
count(3)

# Prediction 4: 3 rows.
with conn:
    conn.execute("INSERT INTO log VALUES ('09:20', 4)")
    conn.execute("INSERT INTO log VALUES ('09:25', 6)")
count(4)

# Step 5 (my own). Prediction: 5 rows; two committed rows, then one rolled back.
with conn:
    conn.execute("INSERT INTO log VALUES ('09:30', 1)")
    conn.execute("INSERT INTO log VALUES ('09:35', 2)")
conn.execute("INSERT INTO log VALUES ('09:40', 3)")
conn.rollback()
count(5)
