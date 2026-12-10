"""In-memory repositories for tests."""

from datetime import date

from dashboard.base_account import BaseAccount
from dashboard.errors import AccountNotFoundError
from dashboard.transaction import Transaction


class InMemoryTransactionRepository:
    def __init__(self) -> None:
        self.rows: list[Transaction] = []

    def add(self, transaction: Transaction) -> None:
        self.add_batch([transaction])

    def add_batch(self, transactions: list[Transaction]) -> None:
        if any(t.account_id is None for t in transactions):
            raise ValueError("transaction has no account_id")
        self.rows.extend(transactions)

    def get_by_account(self, account_id: str) -> list[Transaction]:
        return [t for t in self.rows if t.account_id == account_id]

    def get_by_date_range(self, account_id: str, start: date, end: date) -> list[Transaction]:
        return [
            t
            for t in self.get_by_account(account_id)
            if start.isoformat() <= t.date <= end.isoformat()
        ]


class InMemoryAccountRepository:
    def __init__(self) -> None:
        self.rows: dict[str, BaseAccount] = {}

    def add(self, account: BaseAccount) -> None:
        self.rows[account.id] = account

    def get(self, account_id: str) -> BaseAccount:
        try:
            return self.rows[account_id]
        except KeyError:
            raise AccountNotFoundError(account_id) from None

    def list_all(self) -> list[BaseAccount]:
        return list(self.rows.values())
