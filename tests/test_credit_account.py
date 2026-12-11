"""Unit tests for CreditAccount's overridden balance property (Lesson 12)."""

import pytest

from dashboard.credit_account import CreditAccount
from dashboard.exceptions import AccountError


def test_charge_within_credit_limit_goes_negative() -> None:
    """A charge that pushes the balance negative but within credit_limit succeeds."""
    account = CreditAccount("Rewards Card", balance=0.0, credit_limit=500.0)
    account.withdraw(200.0)
    assert account.balance == -200.0


def test_charge_exceeding_credit_limit_raises_account_error() -> None:
    """A charge over credit_limit raises AccountError and leaves the balance unchanged."""
    account = CreditAccount("Rewards Card", balance=0.0, credit_limit=500.0)
    with pytest.raises(AccountError):
        account.withdraw(600.0)
    assert account.balance == 0.0


def test_available_credit_reflects_negative_balance() -> None:
    """available_credit correctly reflects a negative balance."""
    account = CreditAccount("Rewards Card", balance=0.0, credit_limit=500.0)
    account.withdraw(150.0)
    assert account.available_credit == 350.0
