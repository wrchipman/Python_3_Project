"""Property: the descriptor accepts exactly the non-negative numbers."""

from hypothesis import example, given
from hypothesis import strategies as st

from dashboard.transaction import Transaction


@given(amount=st.floats(allow_nan=False, allow_infinity=False))
@example(amount=-0.0)
def test_validated_amount_property(amount: float) -> None:
    transaction = Transaction(1.0, "2026-01-01", "x", "a")
    try:
        transaction.amount = amount
    except ValueError:
        accepted = False
    else:
        accepted = True
    assert accepted == (amount >= 0)
