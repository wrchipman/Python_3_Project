from collections.abc import Iterator

import pytest


class Greenhouse:
    def __init__(self) -> None:
        self.misted: list[str] = []

    def mist(self, plant: str) -> None:
        if not plant:
            raise ValueError("plant name is required")
        self.misted.append(plant)


@pytest.fixture  # was scope="module": one house was shared, so tests saw each other's plants
def greenhouse() -> Iterator[Greenhouse]:
    house = Greenhouse()
    yield house  # was return: the teardown line after it could never run
    print("greenhouse closed")


def test_mist_fern(greenhouse: Greenhouse) -> None:
    greenhouse.mist("fern")
    assert greenhouse.misted == ["fern"]


def test_mist_nothing(greenhouse: Greenhouse) -> None:
    with pytest.raises(ValueError, match="name is required"):  # any ValueError used to pass
        greenhouse.mist("")


def test_starts_empty(greenhouse: Greenhouse) -> None:  # parameter was misspelled "greenhous"
    assert greenhouse.misted == []
