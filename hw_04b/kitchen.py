import humanfriendly


def batches_per_hour(minutes: int, log: list[str] | None = None) -> int | None:
    if log is None:
        log = []
    try:
        log.append(humanfriendly.format_timespan(minutes * 60))
        return 60 // minutes
    except ZeroDivisionError:
        return None
