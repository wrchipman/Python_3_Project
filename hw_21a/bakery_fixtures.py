from collections.abc import Iterator

import pytest


@pytest.fixture(scope="module")
def flour() -> Iterator[str]:
    print("flour in")
    yield "flour"
    print("flour out")


@pytest.fixture
def dough(flour: str) -> Iterator[str]:
    print("dough mixed")
    yield flour + "-dough"
    print("dough binned")


@pytest.fixture
def oven() -> Iterator[str]:
    print("oven on")
    yield "oven"
    print("oven off")


def test_rise(dough: str, oven: str) -> None:
    print("rising")
    assert dough.endswith("dough")


def test_bake(oven: str) -> None:
    print("baking")
    assert oven == "oven"


def test_proof(dough: str) -> None:
    print("proofing")
    assert "dough" in dough
