"""Create the fixed sample statements in data/sample/."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

from dashboard.importing import RawImportRow

SAMPLE_DIR = Path("data/sample")
FILES = 20
ROWS = 5_000


def main() -> None:
    rng = random.Random(465)
    first_day = date(2024, 1, 1)
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)
    for number in range(1, FILES + 1):
        path = SAMPLE_DIR / f"statement_{number:02d}.csv"
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(RawImportRow.__annotations__))
            writer.writeheader()
            for row in range(ROWS):
                writer.writerow(
                    RawImportRow(
                        date=(first_day + timedelta(days=rng.randrange(700))).isoformat(),
                        amount=f"{rng.uniform(0.01, 1000):.2f}",
                        category=rng.choice(["Groceries", "Rent", "Dining", "Travel"]),
                        account_name=rng.choice(["Checking", "Savings"]),
                        description=f"file {number} row {row}",
                    )
                )
    print(f"wrote {FILES} files of {ROWS} rows to {SAMPLE_DIR}")


if __name__ == "__main__":
    main()
