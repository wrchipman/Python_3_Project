"""Tests for verify_api_key."""

import unittest
from unittest import mock

from fastapi import HTTPException

from dashboard.api.dependencies import verify_api_key


class TestVerifyApiKey(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        patcher = mock.patch.dict("os.environ", {"DASHBOARD_API_KEY": "test-only-value"})
        patcher.start()
        self.addCleanup(patcher.stop)

    async def test_right_key(self) -> None:
        await verify_api_key("test-only-value")

    async def test_wrong_and_non_ascii_keys(self) -> None:
        for key in ("wrong", "clé"):
            with self.assertRaises(HTTPException) as caught:
                await verify_api_key(key)
            self.assertEqual(caught.exception.status_code, 403)
