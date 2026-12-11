# mypy could not catch reading inv['diet'] on an invite that has no diet. The key
# is NotRequired, so its value type is known (str), but mypy 2.x does not report
# a plain [] read of an optional key by default; whether it is there is runtime data.
from typing import NotRequired, TypedDict


class Invite(TypedDict):
    guest: str
    seats: int
    diet: NotRequired[str]


def make_invites() -> list[Invite]:
    return [
        {"guest": "Ana", "seats": 2},
        {"guest": "Ben", "seats": 1, "diet": "vegan"},
        {"guest": "Cy", "seats": 3},
    ]


def diet_report(invites: list[Invite]) -> list[str]:
    lines = []
    for inv in invites:
        lines.append(f"{inv['guest']}: {inv.get('diet', 'none')}")
    return lines


print(diet_report(make_invites()))
