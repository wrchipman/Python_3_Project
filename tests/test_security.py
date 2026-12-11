"""sanitize_filename."""

import pytest

from dashboard.security import sanitize_filename


@pytest.mark.parametrize("name", ["march.csv", "statement 2026.csv", ".hidden", "a..b.csv"])
def test_accepts(name: str) -> None:
    assert sanitize_filename(name) == name


@pytest.mark.parametrize(
    "name", ["", ".", "..", "../march.csv", "/etc/passwd", "a\\b.csv", "a\0.csv"]
)
def test_rejects(name: str) -> None:
    with pytest.raises(ValueError):
        sanitize_filename(name)
