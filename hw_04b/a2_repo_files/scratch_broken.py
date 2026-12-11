import os


def remember(item: str, seen: list[str] = []) -> list[str]:
    try:
        seen.append(item)
    except:
        pass
    return seen
