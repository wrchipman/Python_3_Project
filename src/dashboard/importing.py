"""Types for importing statement files."""

from typing import TypedDict


class RawImportRow(TypedDict):
    """One row of a transactions CSV file, before validation."""

    date: str
    amount: str
    category: str
    account_name: str
    description: str
