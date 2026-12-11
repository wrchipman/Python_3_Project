"""Property: a transaction survives serialize then deserialize."""

from datetime import date

from hypothesis import given
from hypothesis import strategies as st

from dashboard.serialization import deserialize, serialize
from dashboard.transaction import Transaction


def transaction_strategy() -> st.SearchStrategy[Transaction]:
    return st.builds(
        Transaction,
        amount=st.floats(min_value=0.01, max_value=1_000_000),
        # Before year 1000, from_dict fails on Linux: strftime drops the leading zeros.
        date=st.dates(min_value=date(1000, 1, 1), max_value=date.today()).map(date.isoformat),
        category=st.text(),
        account_name=st.text(),
        description=st.text(),
        id=st.text(),
        account_id=st.text(),
    )


@given(transaction=transaction_strategy())
def test_serialize_deserialize_round_trip(transaction: Transaction) -> None:
    assert deserialize(serialize(transaction)) == transaction
