"""Unit tests for the Transaction class."""

import pytest

from dashboard.transaction import Transaction


def test_amount_stored_correctly() -> None:
    """The amount passed to the constructor is stored unchanged."""
    t = Transaction(42.50, "2026-01-03", "Groceries", "Checking")
    assert t.amount == 42.50


def test_date_stored_as_string() -> None:
    """The date is stored as a validated '%Y-%m-%d' string, not a date object.

        Transaction.date has been a string since Lesson 10/11 and is
        never converted to a datetime.date instance — validation
        happens at construction time, but the stored representation
        stays a string throughout the class's lifetime.
        """
    t = Transaction(42.50, "2026-01-03", "Groceries", "Checking")
    assert isinstance(t.date, str)
    assert t.date == "2026-01-03"


def test_to_dict_contains_all_required_keys() -> None:
    """to_dict() returns a dictionary with all seven expected keys."""
    t = Transaction(42.50, "2026-01-03", "Groceries", "Checking", "Snacks")
    data = t.to_dict()
    expected_keys = {
        "amount",
        "date",
        "category",
        "account_name",
        "description",
        "id",
        "account_id",
    }
    assert set(data.keys()) == expected_keys


def test_from_dict_round_trip() -> None:
    """to_dict() followed by from_dict() reconstructs an equal Transaction."""
    original = Transaction(42.50, "2026-01-03", "Groceries", "Checking", "Snacks")
    reconstructed = Transaction.from_dict(original.to_dict())
    assert reconstructed == original


def test_zero_amount_is_accepted() -> None:
    """Zero is a valid amount from Course 3 on."""
    assert Transaction(0.0, "2026-01-03", "Groceries", "Checking").amount == 0.0


def test_negative_assignment_raises_value_error() -> None:
    """Assigning a negative amount is rejected like constructing with one."""
    t = Transaction(5.0, "2026-01-03", "Groceries", "Checking")
    with pytest.raises(ValueError):
        t.amount = -1


def test_negative_amount_raises_value_error() -> None:
    """Direct construction with a negative amount raises ValueError."""
    with pytest.raises(ValueError):
        Transaction(-10.0, "2026-01-03", "Groceries", "Checking")


def test_invalid_date_string_raises_value_error() -> None:
    """Direct construction with a malformed date string raises ValueError."""
    with pytest.raises(ValueError):
        Transaction(42.50, "03-01-2026", "Groceries", "Checking")
