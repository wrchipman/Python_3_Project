"""Abstract base class for all account types in the Personal Finance Dashboard."""

from abc import ABC, abstractmethod
from typing import Any, ClassVar, Literal

AccountType = Literal["checking", "savings", "credit"]


class BaseAccount(ABC):
    """Defines the required interface every account type must implement.

    Any class representing an account — Account, CreditAccount,
    SavingsAccount, or any future account type — must implement all
    five methods below, and provide balance, to be instantiable.
    """

    registry: ClassVar[dict[str, type["BaseAccount"]]] = {}
    id: str

    def __init_subclass__(cls, account_type: AccountType, **kwargs: Any) -> None:
        """Register every subclass under the account type on its class statement."""
        super().__init_subclass__(**kwargs)
        BaseAccount.registry[account_type] = cls

    @property
    @abstractmethod
    def balance(self) -> float:
        """float: The account's current balance."""
        raise NotImplementedError

    @abstractmethod
    def deposit(self, amount: float) -> bool:
        """Add funds to the account balance.

        Args:
            amount: The amount to deposit.

        Returns:
            True if the deposit succeeded, False otherwise.
        """
        raise NotImplementedError

    @abstractmethod
    def withdraw(self, amount: float) -> bool:
        """Remove funds from the account balance.

        Args:
            amount: The amount to withdraw.

        Returns:
            True if the withdrawal succeeded, False otherwise.
        """
        raise NotImplementedError

    @abstractmethod
    def get_summary(self) -> str:
        """Return a formatted multi-line summary of this account.

        Returns:
            A multi-line string describing the account.
        """
        raise NotImplementedError

    @abstractmethod
    def to_dict(self) -> dict[str, Any]:
        """Serialize this account to a plain dictionary.

        Returns:
            A dictionary representation of this account.
        """
        raise NotImplementedError

    @classmethod
    @abstractmethod
    def from_dict(cls, data: dict[str, Any]) -> "BaseAccount":
        """Construct an account instance from a dictionary.

        Args:
            data: A dictionary of account field values.

        Returns:
            A new instance of the implementing account class.
        """
        raise NotImplementedError