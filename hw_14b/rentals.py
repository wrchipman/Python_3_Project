"""Bug 1: values were pasted into the SQL text, so a quote broke the statement (and
invited injection). Bug 2: the insert was never committed, so no other connection saw it.
"""

import sqlite3


def rent_bike(conn: sqlite3.Connection, bike_id: str, rider: str, day: str) -> None:
    with conn:
        conn.execute(
            "INSERT INTO rentals (bike_id, rider, day) VALUES (?, ?, ?)", (bike_id, rider, day)
        )


def rentals_for(conn: sqlite3.Connection, rider: str) -> list[sqlite3.Row]:
    return conn.execute("SELECT * FROM rentals WHERE rider = ?", (rider,)).fetchall()
