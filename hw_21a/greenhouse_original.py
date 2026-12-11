import pytest


class Greenhouse:
    def __init__(self) -> None:
        self.misted: list[str] = []

    def mist(self, plant: str) -> None:
        if not plant:
            raise ValueError("plant name is required")
        self.misted.append(plant)


@pytest.fixture(scope="module")
def greenhouse() -> Greenhouse:
    house = Greenhouse()
    return house
    print("greenhouse closed")


def test_mist_fern(greenhouse: Greenhouse) -> None:
    greenhouse.mist("fern")
    assert greenhouse.misted == ["fern"]


def test_mist_nothing(greenhouse: Greenhouse) -> None:
    with pytest.raises(ValueError):
        greenhouse.mist("")


def test_starts_empty(greenhous: Greenhouse) -> None:
    assert greenhouse.misted == []
