"""Unit tests for the Category class."""

import pytest

from dashboard.category import Category
from dashboard.exceptions import ValidationError


def test_name_and_type_stored_correctly() -> None:
    """name is normalized (stripped, title-cased) and category_type is stored as given."""
    c = Category(name="  groceries  ", category_type="expense")
    assert c.name == "Groceries"
    assert c.category_type == "expense"


def test_invalid_type_raises_validation_error() -> None:
    """An invalid category_type raises ValidationError, not ValueError.

        This changed in Lesson 19 when Category first became reachable
        from the CLI and needed to be catchable by run()'s
        `except DashboardError` handling.
        """
    with pytest.raises(ValidationError):
        Category(name="Misc", category_type="not_a_real_type")


def test_equality_between_identical_categories() -> None:
    """Two Category instances with the same normalized name and type are equal."""
    c1 = Category(name="Groceries", category_type="expense")
    c2 = Category(name="groceries", category_type="expense")
    assert c1 == c2


def test_inequality_between_different_categories() -> None:
    """Categories with different names or types are not equal."""
    c1 = Category(name="Groceries", category_type="expense")
    c2 = Category(name="Salary", category_type="income")
    assert c1 != c2


def test_hashability_via_set_insertion() -> None:
    """Category instances can be inserted into a set (frozen dataclass is hashable)."""
    c1 = Category(name="Groceries", category_type="expense")
    c2 = Category(name="groceries", category_type="expense")  # equal to c1
    category_set = {c1, c2}
    assert len(category_set) == 1
