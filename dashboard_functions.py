"""Standalone decorator-stacking practice file.

These four stub functions exist only to practice applying decorator
stacks from utils.py. They are NOT wired into the real application.
The real, permanent homes for this logic are:
    - add_transaction   -> Account.deposit() / Account.withdraw() (Lesson 9)
    - load_transactions  -> dashboard/persistence.py (Lesson 18)
    - save_transactions  -> dashboard/persistence.py (Lesson 18)
    - apply_interest     -> SavingsAccount.apply_interest() (Lesson 12)
This file is never imported by main.py or the dashboard package.
"""

from utils import log_to_list, timed, require_positive, retry, rate_limit, call_log


@log_to_list
@require_positive
def add_transaction(amount: float, description: str) -> dict:
    """Stub: simulate adding a transaction.

    Args:
        amount: The transaction amount. Must be positive.
        description: A short description of the transaction.

    Returns:
        A dictionary holding the amount and description.
    """
    return {"amount": amount, "description": description}


@log_to_list
@timed
def load_transactions(filepath: str) -> list:
    """Stub: simulate loading transactions from a file.

    Args:
        filepath: The path to load from.

    Returns:
        An empty list. This is a stub — real loading is implemented
        in dashboard/persistence.py in Lesson 18.
    """
    print(f"(stub) loading from {filepath}")
    return []


@retry(max_attempts=3)
@log_to_list
def save_transactions(filepath: str, data: list) -> int:
    """Stub: simulate saving transactions to a file.

    Args:
        filepath: The path to save to.
        data: The list of transactions to save.

    Returns:
        The number of items in data. No file is written.
    """
    print(f"(stub) saving {len(data)} transactions to {filepath}")
    return len(data)


@log_to_list
@require_positive
def apply_interest(account: dict, rate: float) -> float:
    """Stub: simulate applying interest to an account.

    Args:
        account: A dictionary with a "balance" key.
        rate: The interest rate to apply. Must be positive.

    Returns:
        The new balance.
    """
    account["balance"] += account["balance"] * rate
    return account["balance"]


@rate_limit(max_per_session=3)
def export_report(report_name: str) -> str:
    """Stub: simulate exporting a report, limited to 3 calls per session.

    Args:
        report_name: The name of the report being exported.

    Returns:
        A confirmation string describing the simulated export.
    """
    return f"Exported report: {report_name}"


def main() -> None:
    """Run all dashboard_functions.py demonstration calls (audited __main__ guard)."""
    print(add_transaction(150.00, "Weekly groceries"))
    print(load_transactions("data/transactions.csv"))
    print(save_transactions("data/transactions.csv", [{"amount": 150.00}]))
    print(apply_interest({"balance": 1000.00}, 0.02))

    print("--- call_log contents ---")
    for entry in call_log:
        print(entry)

    print("--- require_positive on negative amount ---")
    try:
        add_transaction(-5, "Refund")
    except ValueError as e:
        print(e)

    print("--- rate_limit test ---")
    for i in range(1, 5):
        try:
            print(export_report(f"report_{i}"))
        except RuntimeError as e:
            print(f"Call {i} failed: {e}")


if __name__ == "__main__":
    main()