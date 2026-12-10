"""Exchange rates from Frankfurter (https://frankfurter.dev), which needs no API key.

GET {base_url}/v2/rate/{base}/{quote} answers with
{"date": "...", "base": "USD", "quote": "EUR", "rate": 0.92}
"""

import math
import time
from typing import Final

import httpx

from dashboard.decorators import retry

CACHE_TTL_SECONDS: Final = 3600.0
RETRY_ATTEMPTS = 3
RETRY_BASE_DELAY = 0.5


class ExchangeRateUnavailable(Exception):
    """Raised when the rate service cannot be reached after retries."""


class ExchangeRateClient:
    def __init__(
        self,
        base_url: str,
        timeout: float = 5.0,
        client: httpx.Client | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._client = client if client is not None else httpx.Client()
        self._cache: dict[tuple[str, str], tuple[float, float]] = {}

    def get_rate(self, base: str, target: str) -> float:
        """Return how much one unit of base is worth in target.

        Raises:
            ExchangeRateUnavailable: If no trustworthy rate can be fetched.
        """
        key = (base, target)
        cached = self._cache.get(key)
        if cached is not None and time.monotonic() - cached[1] < CACHE_TTL_SECONDS:
            return cached[0]
        url = f"{self._base_url}/v2/rate/{base}/{target}"

        def fetch() -> httpx.Response:
            response = self._client.get(url, timeout=self._timeout)
            # Raise (and so retry) only for failures that may pass on their own.
            if response.status_code == 429 or response.status_code >= 500:
                response.raise_for_status()
            return response

        try:
            response = retry(RETRY_ATTEMPTS, backoff=RETRY_BASE_DELAY)(fetch)()
            response.raise_for_status()
            rate = response.json()["rate"]
            if isinstance(rate, bool) or not isinstance(rate, (int, float)):
                raise ValueError(f"rate is not a number: {rate!r}")
            if not math.isfinite(rate) or rate <= 0:
                raise ValueError(f"rate is not positive: {rate!r}")
        except (httpx.HTTPError, KeyError, TypeError, ValueError) as exc:
            raise ExchangeRateUnavailable(f"no rate for {base}/{target}") from exc
        self._cache[key] = (float(rate), time.monotonic())
        return float(rate)
