"""Repository errors."""

from dashboard.exceptions import DashboardError


class AccountNotFoundError(DashboardError):
    """Raised when no stored account has the requested id."""
