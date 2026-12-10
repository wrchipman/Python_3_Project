"""Move the v1 CSV and JSON data into data/dashboard.db through the repositories."""

from pathlib import Path

from sqlalchemy.orm import Session

from dashboard.db.models import Base
from dashboard.db.session import get_engine, get_session
from dashboard.db.sqlalchemy_repository import (
    SqlAlchemyAccountRepository,
    SqlAlchemyTransactionRepository,
)
from dashboard.persistence import load_accounts, load_transactions


def main() -> None:
    db_path = Path("data/dashboard.db")
    db_path.parent.mkdir(exist_ok=True)
    engine = get_engine(db_path)
    Base.metadata.create_all(engine)

    def new_session() -> Session:
        return get_session(engine)

    account_repository = SqlAlchemyAccountRepository(new_session)
    transaction_repository = SqlAlchemyTransactionRepository(new_session)
    accounts = load_accounts("data/accounts.json")
    transactions = load_transactions("data/transactions.csv")

    for account in accounts:
        account_repository.add(account)
    for account in accounts:
        owned = [t for t in transactions if t.account_name == account.name]
        for transaction in owned:
            transaction.account_id = account.id
        transaction_repository.add_batch(owned)
        print(f"{account.name}: {len(owned)} transactions")

    names = {account.name for account in accounts}
    skipped = sum(1 for t in transactions if t.account_name not in names)
    if skipped:
        print(f"skipped {skipped} transactions that name no account")


if __name__ == "__main__":
    main()
