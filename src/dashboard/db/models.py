"""SQLAlchemy models mirroring schema.sql."""

from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class AccountModel(Base):
    __tablename__ = "accounts"
    __table_args__ = (CheckConstraint("type IN ('checking', 'savings', 'credit')"),)

    id: Mapped[str] = mapped_column(primary_key=True)
    type: Mapped[str]
    name: Mapped[str]
    balance: Mapped[float]
    interest_rate: Mapped[float | None]
    credit_limit: Mapped[float | None]
    transactions: Mapped[list["TransactionModel"]] = relationship(back_populates="account")


class TransactionModel(Base):
    __tablename__ = "transactions"
    # Repeats the ValidatedAmount check on purpose: defense in depth.
    __table_args__ = (CheckConstraint("amount >= 0"),)

    id: Mapped[str] = mapped_column(primary_key=True)
    account_id: Mapped[str] = mapped_column(ForeignKey("accounts.id"))
    account_name: Mapped[str]
    amount: Mapped[float]
    category: Mapped[str] = mapped_column(ForeignKey("categories.name"))
    date: Mapped[str]
    description: Mapped[str]
    account: Mapped["AccountModel"] = relationship(back_populates="transactions")


class CategoryModel(Base):
    __tablename__ = "categories"

    name: Mapped[str] = mapped_column(primary_key=True)
    type: Mapped[str | None]
