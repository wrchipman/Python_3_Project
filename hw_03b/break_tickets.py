"""Rebuild the two broken states of tickets.py and show mypy's reports."""

import subprocess
import tempfile
from pathlib import Path

good = Path("tickets.py").read_text()
variants = {
    "missing case": good.replace('        case "critical":\n            return 1\n', ""),
    "reassigned Final": good + "\nMAX_OPEN = 60\n",
}
with tempfile.TemporaryDirectory() as tmp:
    for name, source in variants.items():
        Path(tmp, "tickets.py").write_text(source)
        done = subprocess.run(["mypy", "tickets.py"], cwd=tmp, capture_output=True, text=True)
        print(f"--- {name}\n{done.stdout}", end="")
