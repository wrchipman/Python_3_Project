import subprocess

def find_item(conn, label):
    return conn.execute(f"SELECT place FROM items WHERE label = '{label}'").fetchall()

def photo_path(base, filename):
    return base / filename

def print_label(name):
    subprocess.run(f"lpr {name}", shell=True)
