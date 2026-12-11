# Predictions: a 0; b RuntimeError (garden holds its own reference to the real
# read_rain, so patching weather does nothing); c 10; d 20; e ConnectionError.
from unittest.mock import patch

import pytest

import garden


def test_case_a() -> None:
    with patch("garden.read_rain", return_value=12):
        assert garden.watering_minutes(20) == 0


def test_case_b() -> None:
    with patch("weather.read_rain", return_value=12), pytest.raises(RuntimeError):
        garden.watering_minutes(20)


def test_case_c() -> None:
    with patch("garden.read_rain", return_value=6):
        assert garden.watering_minutes(20) == 10


def test_case_d(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(garden, "read_rain", lambda: 0)
    assert garden.watering_minutes(20) == 20


def test_case_e() -> None:
    with patch("garden.read_rain", side_effect=ConnectionError):
        with pytest.raises(ConnectionError):
            garden.watering_minutes(20)
