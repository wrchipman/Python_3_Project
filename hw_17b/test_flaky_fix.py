import unittest
from collections.abc import Callable

import httpx

import flaky_fix

flaky_fix.BASE_DELAY = 0.001


def client_for(handler: Callable[[httpx.Request], httpx.Response]) -> httpx.Client:
    return httpx.Client(
        transport=httpx.MockTransport(handler), base_url="https://api.lighthouse.example"
    )


class FetchStatusTest(unittest.TestCase):
    def setUp(self) -> None:
        self.requests = 0

    def test_404_is_not_retried(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            self.requests += 1
            return httpx.Response(404)

        with self.assertRaises(httpx.HTTPStatusError):
            flaky_fix.fetch_status(client_for(handler), "/s")
        self.assertEqual(self.requests, 1)

    def test_two_503s_then_success(self) -> None:
        replies = [
            httpx.Response(503),
            httpx.Response(503),
            httpx.Response(200, json={"status": "lit"}),
        ]

        def handler(request: httpx.Request) -> httpx.Response:
            self.requests += 1
            return replies.pop(0)

        self.assertEqual(flaky_fix.fetch_status(client_for(handler), "/s"), "lit")
        self.assertEqual(self.requests, 3)

    def test_timeout_raises_after_four(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            self.requests += 1
            raise httpx.ReadTimeout("slow", request=request)

        with self.assertRaises(httpx.ReadTimeout):
            flaky_fix.fetch_status(client_for(handler), "/s")
        self.assertEqual(self.requests, 4)


if __name__ == "__main__":
    unittest.main()
