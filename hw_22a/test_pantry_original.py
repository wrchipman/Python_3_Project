from unittest.mock import Mock, patch

import pantry


# test_pantry.py (flawed)
def test_enough_flour():
    with patch("supplier.fetch_stock", return_value={"flour": 5}):
        assert pantry.can_bake({"flour": 2}) is True


def test_missing_eggs():
    pantry.fetch_stock = Mock(return_value={"flour": 5})
    assert pantry.can_bake({"flour": 2, "eggs": 1}) is False
