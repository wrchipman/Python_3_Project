"""Manual verification script for the dashboard exception hierarchy.

Run this from the project root: python test_exceptions_manual.py
"""

from dashboard import DashboardError


def main() -> None:
    """Raise DashboardError and catch it as itself and as Exception."""
    try:
        raise DashboardError("ledger is locked")
    except DashboardError as err:
        print("caught DashboardError:", err)

    try:
        raise DashboardError("ledger is locked")
    except Exception as err:
        print("caught by Exception:", err)


if __name__ == "__main__":
    main()
