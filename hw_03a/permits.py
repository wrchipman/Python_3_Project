"""Parking permits described by a Protocol."""

from typing import Protocol, Self


class Permit(Protocol):
    @property
    def days_left(self) -> int: ...

    @classmethod
    def from_code(cls, code: str) -> Self: ...


def _number(code: str) -> int:
    return int(code.split("-")[1])


class DayPass:
    def __init__(self, days: int) -> None:
        self._days = days

    @property
    def days_left(self) -> int:
        return self._days

    @classmethod
    def from_code(cls, code: str) -> Self:
        return cls(_number(code))


class Annual:
    def __init__(self, months: int) -> None:
        self._months = months

    @property
    def days_left(self) -> int:
        return self._months * 30

    @classmethod
    def from_code(cls, code: str) -> Self:
        return cls(_number(code))


def needs_renewal(permits: list[Permit], limit: int) -> list[Permit]:
    return [permit for permit in permits if permit.days_left < limit]


if __name__ == "__main__":
    day = DayPass.from_code("D-3")
    year = Annual.from_code("A-2")
    print(day.days_left, year.days_left)
    print([type(p).__name__ for p in needs_renewal([day, year], 10)])
