"""Group items by a computed key."""

from typing import Callable, TypeVar

K = TypeVar("K")
V = TypeVar("V")


def group_by(items: list[V], key: Callable[[V], K]) -> dict[K, list[V]]:
    groups: dict[K, list[V]] = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups


if __name__ == "__main__":
    print(group_by(["ox", "ant", "bee", "cat"], len))
    print(group_by([], len))
