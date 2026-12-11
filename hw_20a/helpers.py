import subprocess


# SQL injection: the label was pasted into the statement, so it could rewrite the query.
def find_item(conn, label):
    return conn.execute("SELECT place FROM items WHERE label = ?", (label,)).fetchall()


# Path traversal: "..", or an absolute filename, walked out of base.
def photo_path(base, filename):
    path = (base / filename).resolve()
    if not path.is_relative_to(base.resolve()):
        raise ValueError(f"outside the photo folder: {filename}")
    return path


# Command injection: with shell=True the name was parsed as shell code.
def print_label(name):
    subprocess.run(["lpr", "--", name], check=False)
