import subprocess
from pathlib import Path

print(Path("/data") / "/tmp" / "x.txt")
print("/data/reports-old/a.txt".startswith("/data/reports"))
print(Path("/data/reports/../x.txt").resolve())
subprocess.run(["echo", "a; echo b"])
name = "x' OR 1=1 --"
print(f"SELECT 1 FROM t WHERE n = '{name}'")
