"""Debugging helpers. Not part of the public API."""

import gc

from dashboard.base_account import BaseAccount


def count_live_accounts() -> int:
    """Return the number of BaseAccount instances currently alive."""
    return sum(1 for obj in gc.get_objects() if isinstance(obj, BaseAccount))
