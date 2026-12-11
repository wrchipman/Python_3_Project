from hypothesis import given, strategies as st

# At fault: the function. Floor division dropped the partly filled last tray.
def trays_needed(cookies: int, tray_size: int) -> int:
    return -(-cookies // tray_size)

@given(cookies=st.integers(min_value=0, max_value=500), tray_size=st.integers(min_value=1, max_value=24))
def test_trays_hold_all_cookies(cookies: int, tray_size: int) -> None:
    assert trays_needed(cookies, tray_size) * tray_size >= cookies

def pace(distance_km: float, minutes: float) -> float:
    return minutes / distance_km

# At fault: the strategy. st.floats() sent 0 (ZeroDivisionError), negative distances
# (negative pace), nan (every comparison is False) and infinity (pace becomes 0).
@given(
    distance_km=st.floats(min_value=0.1, max_value=500),
    minutes=st.floats(min_value=1, max_value=600),
)
def test_pace_is_positive(distance_km: float, minutes: float) -> None:
    assert pace(distance_km, minutes) > 0

def shout(text: str) -> str:
    return text.upper() + "!"

# At fault: the property. shout adds a "!" every time, so it was never idempotent.
@given(text=st.text())
def test_shout_is_idempotent(text: str) -> None:
    assert shout(shout(text)) == shout(text) + "!"
