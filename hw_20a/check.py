import sqlite3
import subprocess
from pathlib import Path

import helpers

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE items (label TEXT, place TEXT)")
conn.execute("INSERT INTO items VALUES ('hat', 'shelf 2')")
print(helpers.find_item(conn, "x' OR '1'='1' --"))

for name in ("../../x", "/etc/hosts"):
    try:
        helpers.photo_path(Path("photos"), name)
    except ValueError as exc:
        print("ValueError:", exc)


def record(command, **kwargs):  # stand in for lpr: show what would be run
    print("would run:", command, kwargs)


subprocess.run = record
helpers.print_label("a.txt; echo hi")
