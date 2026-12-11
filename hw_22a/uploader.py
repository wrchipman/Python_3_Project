import time

from storage import put


def upload_with_retry(path: str, attempts: int = 3) -> bool:
    for attempt in range(attempts):
        try:
            put(path)
        except ConnectionError:
            if attempt < attempts - 1:
                time.sleep(2**attempt)
        else:
            return True
    return False
