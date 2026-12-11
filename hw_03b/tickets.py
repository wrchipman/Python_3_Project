"""Reply promises per ticket priority, checked for completeness by mypy."""

from typing import Final, Literal, assert_never

Priority = Literal["low", "normal", "urgent", "critical"]

MAX_OPEN: Final = 50

# Report after adding "critical" to the alias and nothing else:
#   error: Argument 1 to "assert_never" has incompatible type "Literal['critical']";
#   expected "Never"  [arg-type]
# Report after adding the line MAX_OPEN = 60:
#   error: Cannot assign to final name "MAX_OPEN"  [misc]


def reply_hours(priority: Priority) -> int:
    match priority:
        case "low":
            return 72
        case "normal":
            return 24
        case "urgent":
            return 4
        case "critical":
            return 1
        case _:
            assert_never(priority)


if __name__ == "__main__":
    print(reply_hours("urgent"), reply_hours("critical"), MAX_OPEN)
