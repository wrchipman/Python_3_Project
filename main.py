"""Entry point for the Personal Finance Dashboard application."""

from pathlib import Path

from sqlalchemy.orm import Session

from dashboard import Dashboard
from dashboard.db.models import Base
from dashboard.db.session import get_engine, get_session
from dashboard.db.sqlalchemy_repository import (
    SqlAlchemyAccountRepository,
    SqlAlchemyTransactionRepository,
)

DB_PATH = Path("data/dashboard.db")


def main() -> None:
    """Run the Personal Finance Dashboard application."""
    DB_PATH.parent.mkdir(exist_ok=True)
    engine = get_engine(DB_PATH)
    Base.metadata.create_all(engine)

    def new_session() -> Session:
        return get_session(engine)

    dashboard = Dashboard(
        transactions=SqlAlchemyTransactionRepository(new_session),
        accounts=SqlAlchemyAccountRepository(new_session),
    )
    dashboard.run()


if __name__ == "__main__":
    main()
