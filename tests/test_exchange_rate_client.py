"""Replaces the network: an httpx.MockTransport stands in for the rate service,
so the real client code runs and nothing leaves the machine.
"""

import httpx
import pytest

from dashboard.clients.exchange_rate import ExchangeRateClient, ExchangeRateUnavailable


@pytest.fixture
def mock_transport() -> httpx.MockTransport:
    def handle(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/USD/EUR"):
            return httpx.Response(200, json={"rate": 0.92})
        raise httpx.ConnectError("network is down", request=request)

    return httpx.MockTransport(handle)


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("dashboard.decorators.time.sleep", lambda seconds: None)


def make(transport: httpx.MockTransport) -> ExchangeRateClient:
    return ExchangeRateClient("https://rates.test", client=httpx.Client(transport=transport))


def test_get_rate_success(mock_transport: httpx.MockTransport) -> None:
    assert make(mock_transport).get_rate("USD", "EUR") == 0.92


def test_get_rate_network_failure_degrades_gracefully(
    mock_transport: httpx.MockTransport,
) -> None:
    with pytest.raises(ExchangeRateUnavailable):
        make(mock_transport).get_rate("USD", "GBP")
