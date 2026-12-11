"""Report every bad row at once with an ExceptionGroup."""

from typing import Any


def validate_rows(rows: list[dict[str, Any]]) -> None:
    problems: list[Exception] = []
    for number, row in enumerate(rows, start=1):
        if "quantity" not in row:
            problems.append(LookupError(f"row {number}: no quantity"))
        elif not isinstance(row["quantity"], int):
            problems.append(TypeError(f"{row['label']}: quantity must be a whole number"))
        elif row["quantity"] < 0:
            problems.append(ValueError(f"{row['label']}: quantity below zero"))
    if problems:
        raise ExceptionGroup("invalid rows", problems)


def report(name: str, errors: tuple[BaseException, ...]) -> None:
    print(f"{name} {len(errors)}")
    for error in errors:
        print(f"  {error}")


def show_problems(rows: list[dict[str, Any]]) -> None:
    try:
        validate_rows(rows)
    except* LookupError as group:
        report("LookupError", group.exceptions)
    except* TypeError as group:
        report("TypeError", group.exceptions)
    except* ValueError as group:
        report("ValueError", group.exceptions)


BAD = [
    {"label": "rice"},
    {"label": "beans", "quantity": "two"},
    {"label": "oats", "quantity": -1},
]
GOOD = [{"label": "salt", "quantity": 4}]

if __name__ == "__main__":
    print("bad rows:")
    show_problems(BAD)
    print("good rows:")
    show_problems(GOOD)
    print("done")
