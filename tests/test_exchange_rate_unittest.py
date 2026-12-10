"""Tests for ExchangeRateClient on a mock transport."""

import unittest
from unittest import mock

import httpx

from dashboard.clients import exchange_rate
from dashboard.clients.exchange_rate import ExchangeRateClient, ExchangeRateUnavailable
from dashboard.dashboard import Dashboard
from tests.fakes import InMemoryAccountRepository, InMemoryTransactionRepository


class TestExchangeRateClient(unittest.TestCase):
    def make(self, status: int, body: object) -> ExchangeRateClient:
        self.calls = 0

        def handle(request: httpx.Request) -> httpx.Response:
            self.calls += 1
            return httpx.Response(status, json=body)

        transport = httpx.MockTransport(handle)
        return ExchangeRateClient("https://rates.test", client=httpx.Client(transport=transport))

    def setUp(self) -> None:
        patcher = mock.patch.object(exchange_rate, "RETRY_BASE_DELAY", 0.01)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_rate_is_cached(self) -> None:
        client = self.make(200, {"rate": 0.92})
        self.assertEqual(client.get_rate("USD", "EUR"), 0.92)
        self.assertEqual(client.get_rate("USD", "EUR"), 0.92)
        self.assertEqual(self.calls, 1)

    def test_503_is_retried_then_reported(self) -> None:
        client = self.make(503, {})
        with self.assertRaises(ExchangeRateUnavailable):
            client.get_rate("USD", "EUR")
        self.assertEqual(self.calls, exchange_rate.RETRY_ATTEMPTS)

    def test_404_and_bad_shape_are_not_retried(self) -> None:
        for status, body in ((404, {}), (200, {"nothing": 1}), (200, [1]), (200, {"rate": "x"})):
            client = self.make(status, body)
            with self.assertRaises(ExchangeRateUnavailable):
                client.get_rate("USD", "EUR")
            self.assertEqual(self.calls, 1)

    def test_dashboard_falls_back_to_native(self) -> None:
        dashboard = Dashboard(
            InMemoryTransactionRepository(),
            InMemoryAccountRepository(),
            rate_client=self.make(503, {}),
            display_currency="EUR",
        )
        self.assertEqual(dashboard.format_money(10), "$10.00")
