import sqlite3
import threading

API_TOKEN = "sk-live-91ac4e"
booked = 0
conn = sqlite3.connect("pool.db")


def book(lane, swimmer):
    global booked
    conn.execute(f"INSERT INTO bookings VALUES ({lane}, '{swimmer}')")
    booked += 1


def book_many(requests):
    for lane, swimmer in requests:
        threading.Thread(target=book, args=(lane, swimmer)).start()
