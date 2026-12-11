from functools import lru_cache


@lru_cache(maxsize=3)
def fare(zone: int, peak: bool) -> int:
    return zone * (3 if peak else 2)


def show(label: str, result: int) -> None:
    info = fare.cache_info()
    print(f"{label:22} hits={info.hits} misses={info.misses} currsize={info.currsize}")


show("fare(1, False)", fare(1, False))
show("fare(2, False)", fare(2, False))
show("fare(1, False)", fare(1, False))
show("fare(1, peak=False)", fare(1, peak=False))
show("fare(3, True)", fare(3, True))
show("fare(4, True)", fare(4, True))
show("fare(2, False)", fare(2, False))
