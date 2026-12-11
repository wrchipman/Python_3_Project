import os
import humanfriendly


def batches_per_hour(minutes, log=[]):
    try:
        log.append(humanfriendly.format_timespan(minutes * 60))
        return 60 // minutes
    except:
        return None
