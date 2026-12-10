"""Structural types shared across the dashboard."""

from typing import Any, Protocol, Self


class Serializable(Protocol):
    """Anything that can round-trip through a plain dictionary."""

    def to_dict(self) -> dict[str, Any]: ...

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self: ...
