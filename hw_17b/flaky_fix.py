"""The corrected status checker.

Problems in the original: POST for a read (unsafe to repeat); no injected client and
no deliberate timeout; no status check; every exception is retried, including ones
that can never succeed; a fixed one-second sleep with no backoff or jitter; it also
sleeps after the last attempt; and it returns None, hiding the real failure.
"""

import random
import time

import httpx

BASE_DELAY = 0.5
ATTEMPTS = 4
TIMEOUT = 5.0


def _pause(attempt: int) -> None:
    time.sleep(BASE_DELAY * 2**attempt + random.uniform(0, BASE_DELAY))


def fetch_status(client: httpx.Client, path: str) -> str:
    for attempt in range(ATTEMPTS):
        last = attempt == ATTEMPTS - 1
        try:
            response = client.get(path, timeout=TIMEOUT)
            response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code < 500 or last:
                raise
        except httpx.TransportError:
            if last:
                raise
        else:
            data = response.json()  # a non-JSON body raises a ValueError subclass
            if not isinstance(data, dict) or not isinstance(data.get("status"), str):
                raise ValueError("reply has no status text")
            return str(data["status"])
        _pause(attempt)
    raise AssertionError("unreachable")
