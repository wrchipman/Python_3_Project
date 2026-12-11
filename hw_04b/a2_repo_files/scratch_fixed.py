def remember(item: str, seen: list[str] | None = None) -> list[str]:
    if seen is None:
        seen = []
    try:
        seen.append(item)
    except AttributeError:
        pass
    return seen
