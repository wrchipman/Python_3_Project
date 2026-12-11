"""ExchangeRateClient on a mock transport."""

import httpx
import pytest

from dashboard.clients import exchange_rate
from dashboard.clients.exchange_rate import ExchangeRateClient, ExchangeRateUnavailable
from dashboard.dashboard import Dashboard
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


@pytest.fixture(autouse=True)
def short_delay(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(exchange_rate, "RETRY_BASE_DELAY", 0.01)


def make(status: int, body: object) -> tuple[ExchangeRateClient, list[httpx.Request]]:
    calls: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(status, json=body)

    client = httpx.Client(transport=httpx.MockTransport(handle))
    return ExchangeRateClient("https://rates.test", client=client), calls


def test_rate_is_cached() -> None:
    client, calls = make(200, {"rate": 0.92})
    assert client.get_rate("USD", "EUR") == 0.92
    assert client.get_rate("USD", "EUR") == 0.92
    assert len(calls) == 1


def test_503_is_retried_then_reported() -> None:
    client, calls = make(503, {})
    with pytest.raises(ExchangeRateUnavailable):
        client.get_rate("USD", "EUR")
    assert len(calls) == exchange_rate.RETRY_ATTEMPTS


@pytest.mark.parametrize(
    "status,body", [(404, {}), (200, {"nothing": 1}), (200, [1]), (200, {"rate": "x"})]
)
def test_404_and_bad_shape_are_not_retried(status: int, body: object) -> None:
    client, calls = make(status, body)
    with pytest.raises(ExchangeRateUnavailable):
        client.get_rate("USD", "EUR")
    assert len(calls) == 1


def test_dashboard_falls_back_to_native() -> None:
    dashboard = Dashboard(
        InMemoryTransactionRepository(),
        InMemoryAccountRepository(),
        rate_client=make(503, {})[0],
        display_currency="EUR",
    )
    assert dashboard.format_money(10) == "$10.00"
