"""Frozen reservation records; every change makes a new one."""

from dataclasses import dataclass, replace


@dataclass(frozen=True, slots=True, kw_only=True)
class Reservation:
    guest: str
    nights: int
    room: str = "standard"


def extend(r: Reservation, extra: int) -> Reservation:
    return replace(r, nights=r.nights + extra)


def upgrade(r: Reservation, room: str) -> Reservation:
    return replace(r, room=room)


if __name__ == "__main__":
    r = Reservation(guest="Ana", nights=2)
    print(extend(r, 1).nights, r.nights, upgrade(r, "suite").room)
