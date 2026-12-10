"""Tests for db_path_from_env."""

import os
import unittest
from pathlib import Path

from dashboard.db.session import db_path_from_env


class TestDbPathFromEnv(unittest.TestCase):
    def setUp(self) -> None:
        self.saved = os.environ.pop("DASHBOARD_DB_PATH", None)

    def tearDown(self) -> None:
        os.environ.pop("DASHBOARD_DB_PATH", None)
        if self.saved is not None:
            os.environ["DASHBOARD_DB_PATH"] = self.saved

    def test_set(self) -> None:
        os.environ["DASHBOARD_DB_PATH"] = "elsewhere.db"
        self.assertEqual(db_path_from_env(), Path("elsewhere.db"))

    def test_unset(self) -> None:
        self.assertEqual(db_path_from_env(), Path("data/dashboard.db"))
