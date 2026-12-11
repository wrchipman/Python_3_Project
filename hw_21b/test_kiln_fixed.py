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


@pytest.mark.parametrize("cone", [1, 6, 10])  # a loop hid which cone failed and stopped early
def test_cone_values(kiln: Kiln, cone: int) -> None:  # unannotated: mypy --strict rejected it
    kiln.fire(cone)
    assert kiln.firings[-1] == cone


def test_cone_zero(kiln: Kiln) -> None:
    with pytest.raises(ValueError, match="1 or higher"):  # any ValueError used to pass
        kiln.fire(0)


@pytest.mark.parametrize("cone,expected", [(1, 1.1), (3, 3.3)])
def test_hours(kiln: Kiln, cone: int, expected: float) -> None:
    assert kiln.heat_hours(cone) == pytest.approx(expected)  # exact float == failed for 3.3
