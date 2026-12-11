"""Run every command listed in each hw_*/runs.txt and record the real output.

Usage: python run_all.py [hw_01a ...]
A line in runs.txt is "name :: shell command". Output goes to name.out.txt.
"""

import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    folders = [ROOT / name for name in sys.argv[1:]] or sorted(ROOT.glob("hw_*"))
    for folder in folders:
        runs = folder / "runs.txt"
        if not runs.exists():
            continue
        for line in runs.read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            name, command = (part.strip() for part in line.split("::", 1))
            done = subprocess.run(
                command, shell=True, cwd=folder, text=True, timeout=300,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
            output = done.stdout.replace(sys.prefix, "<venv>").replace(str(ROOT), "<repo>")
            (folder / f"{name}.out.txt").write_text(
                f"$ {command}\n# Python {platform.python_version()}\n{output}"
                f"[exit code {done.returncode}]\n"
            )
            print(f"{folder.name}/{name}: exit {done.returncode}")


if __name__ == "__main__":
    main()
