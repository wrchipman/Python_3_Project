from unittest.mock import patch

import pytest

import pantry
import supplier


# Wrong: it patched supplier.fetch_stock, but pantry looks the name up in its own module.
# So the real warehouse was called, and a later test could hit it the same way unnoticed.
def test_enough_flour() -> None:
    with patch("pantry.fetch_stock", autospec=True, return_value={"flour": 5}):
        assert pantry.can_bake({"flour": 2}) is True


# Wrong: it assigned a bare Mock over pantry.fetch_stock and never put the original back.
# Every later test would see the fake, and a Mock with no spec accepts any call.
def test_missing_eggs() -> None:
    with patch("pantry.fetch_stock", autospec=True, return_value={"flour": 5}) as fake:
        assert pantry.can_bake({"flour": 2, "eggs": 1}) is False
        fake.assert_called_once_with()


def test_real_supplier_is_untouched() -> None:
    with pytest.raises(RuntimeError):
        pantry.fetch_stock()
    assert pantry.fetch_stock is supplier.fetch_stock
