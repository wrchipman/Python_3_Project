import pytest


class Kiln:
    def __init__(self) -> None:
        self.firings: list[int] = []

    def fire(self, cone: int) -> None:
        if cone < 1:
            raise ValueError("cone must be 1 or higher")
        self.firings.append(cone)

    def heat_hours(self, cone: int) -> float:
        return cone * 1.1


@pytest.fixture
def kiln() -> Kiln:
    return Kiln()


def test_cone_values(kiln):
    for cone in [1, 6, 10]:
        kiln.fire(cone)
        assert kiln.firings[-1] == cone


def test_cone_zero(kiln: Kiln) -> None:
    with pytest.raises(ValueError):
        kiln.fire(0)


@pytest.mark.parametrize("cone,expected", [(1, 1.1), (3, 3.3)])
def test_hours(kiln: Kiln, cone: int, expected: float) -> None:
    assert kiln.heat_hours(cone) == expected
