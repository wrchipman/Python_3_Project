import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):
    from check_schema import conn

print("serves:", conn.execute("SELECT serves FROM recipes WHERE id = 1").fetchone()[0])
