import pytest

from shipping import shipping_cost


@pytest.mark.parametrize(
    "weight,express,price",
    [
        pytest.param(0.5, False, 4.0, id="light"),
        pytest.param(1, False, 4.0, id="edge-1kg"),
        pytest.param(1.01, False, 7.5, id="just-over-1kg"),
        pytest.param(5, False, 7.5, id="edge-5kg"),
        pytest.param(5.01, False, 15.0, id="just-over-5kg"),
        pytest.param(20, False, 15.0, id="edge-20kg"),
        pytest.param(1, True, 6.0, id="express-1kg"),
        pytest.param(5.5, True, 22.5, id="express-5.5kg"),
    ],
)
def test_price(weight: float, express: bool, price: float) -> None:
    assert shipping_cost(weight, express) == pytest.approx(price)


@pytest.mark.parametrize(
    "weight,message",
    [
        pytest.param(0, "weight must be positive", id="zero"),
        pytest.param(-2, "weight must be positive", id="negative"),
        pytest.param(20.01, "parcel too heavy", id="too-heavy"),
    ],
)
def test_rejected(weight: float, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        shipping_cost(weight, False)
