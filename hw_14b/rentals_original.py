import sqlite3


def rent_bike(conn: sqlite3.Connection, bike_id: str, rider: str, day: str) -> None:
    conn.execute(
        f"INSERT INTO rentals (bike_id, rider, day) VALUES ('{bike_id}', '{rider}', '{day}')"
    )


def rentals_for(conn: sqlite3.Connection, rider: str) -> list[sqlite3.Row]:
    return conn.execute(f"SELECT * FROM rentals WHERE rider = '{rider}'").fetchall()
