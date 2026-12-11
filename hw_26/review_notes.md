- database, `book()` insert: values are pasted into the SQL, so a swimmer name can
  rewrite the statement. Use `?` placeholders.
- database, `book()`: there is no commit, so bookings are lost when the program ends.
  Could the insert run inside `with conn:`?
- concurrency, `conn`: one connection made at import is used from other threads,
  which sqlite3 refuses (`ProgrammingError`), so every `book_many` booking fails.
  Open a connection per thread, or do we need threads here at all?
- concurrency, `booked += 1`: an unlocked read-modify-write can lose counts. Could
  the count come from `SELECT COUNT(*)` instead of a global?
- concurrency, `book_many()`: threads are never joined, so the caller cannot know
  they finished or failed. A `ThreadPoolExecutor` would surface the errors.
- edges, `API_TOKEN`: a live-looking secret is committed. Rotate it now and read it
  from the environment.
- edges, `book()`: nothing stops a lane being booked twice or a lane that does not
  exist. What should happen to the second swimmer?
- types, `book()` and `book_many()`: no annotations, so mypy checks nothing here.
  Add `lane: int, swimmer: str`.
- database, `Booking.waitlisted`: the model gains a column with no migration, so an
  existing database will not have it. Please add the Alembic revision.
