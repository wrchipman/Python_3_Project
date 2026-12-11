"""Unit tests for the Account class."""

import pytest

from dashboard.account import Account
from dashboard.exceptions import AccountError, ValidationError


def test_initial_balance() -> None:
    """A new Account stores the balance it was constructed with."""
    account = Account("Checking", "checking", 500.0)
    assert account.balance == 500.0


def test_deposit_happy_path() -> None:
    """Depositing a positive amount increases the balance."""
    account = Account("Checking", "checking", 500.0)
    account.deposit(100.0)
    assert account.balance == 600.0


def test_withdraw_happy_path() -> None:
    """Withdrawing a valid amount decreases the balance."""
    account = Account("Checking", "checking", 500.0)
    account.withdraw(200.0)
    assert account.balance == 300.0


def test_withdraw_exact_balance() -> None:
    """Withdrawing exactly the full balance succeeds and leaves 0.0."""
    account = Account("Checking", "checking", 500.0)
    account.withdraw(500.0)
    assert account.balance == 0.0


def test_withdraw_overdraft_raises_account_error() -> None:
    """Withdrawing more than the balance raises AccountError."""
    account = Account("Checking", "checking", 100.0)
    with pytest.raises(AccountError):
        account.withdraw(200.0)


def test_deposit_non_positive_raises_validation_error() -> None:
    """Depositing a non-positive amount raises ValidationError."""
    account = Account("Checking", "checking", 100.0)
    with pytest.raises(ValidationError):
        account.deposit(-50.0)


def test_get_summary_returns_string() -> None:
    """get_summary() returns a string, not None or a printed side effect."""
    account = Account("Checking", "checking", 500.0)
    summary = account.get_summary()
    assert isinstance(summary, str)
    assert "Checking" in summary


def test_to_dict_from_dict_round_trip() -> None:
    """to_dict() followed by from_dict() reconstructs an equivalent Account."""
    original = Account("Checking", "checking", 500.0)
    data = original.to_dict()
    reconstructed = Account.from_dict(data)
    assert reconstructed.name == original.name
    assert reconstructed.account_type == original.account_type
    assert reconstructed.balance == original.balance
