"""The ValidatedAmount descriptor."""

import pytest

from dashboard.transaction import Transaction


@pytest.mark.parametrize(
    "amount,should_raise",
    [(-1.0, True), (0.0, False), (100.0, False), (-0.01, True), (1_000_000.0, False)],
)
def test_validated_amount(amount: float, should_raise: bool) -> None:
    if should_raise:
        with pytest.raises(ValueError):
            Transaction(amount, "2026-01-01", "x", "a")
    else:
        assert Transaction(amount, "2026-01-01", "x", "a").amount == amount
