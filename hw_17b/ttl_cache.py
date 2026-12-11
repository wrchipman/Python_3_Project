import time
from collections.abc import Callable


class TtlCache:
    def __init__(self, ttl: float, clock: Callable[[], float] = time.monotonic) -> None:
        self._ttl = ttl
        self._clock = clock
        self._entries: dict[str, tuple[float, float]] = {}

    def get_or_fetch(self, key: str, fetch: Callable[[], float]) -> float:
        entry = self._entries.get(key)
        if entry is not None and self._clock() - entry[0] < self._ttl:
            return entry[1]
        value = fetch()
        self._entries[key] = (self._clock(), value)
        return value
