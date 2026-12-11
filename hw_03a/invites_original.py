from typing import NotRequired, TypedDict


class Invite(TypedDict):
    guest: str
    seats: int
    diet: NotRequired[str]


def make_invites() -> list[Invite]:
    return [
        {"guest": "Ana", "seats": 2},
        {"guest": "Ben", "seat": 1, "diet": "vegan"},
        {"guest": "Cy", "seats": "3"},
    ]


def diet_report(invites: list[Invite]) -> list[str]:
    lines = []
    for inv in invites:
        lines.append(f"{inv['guest']}: {inv['diet']}")
    return lines


print(diet_report(make_invites()))
