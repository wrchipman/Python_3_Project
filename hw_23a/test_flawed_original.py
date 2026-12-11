from hypothesis import given, strategies as st

def trays_needed(cookies: int, tray_size: int) -> int:
    return cookies // tray_size

@given(cookies=st.integers(min_value=0, max_value=500), tray_size=st.integers(min_value=1, max_value=24))
def test_trays_hold_all_cookies(cookies: int, tray_size: int) -> None:
    assert trays_needed(cookies, tray_size) * tray_size >= cookies

def pace(distance_km: float, minutes: float) -> float:
    return minutes / distance_km

@given(distance_km=st.floats(), minutes=st.floats(min_value=1, max_value=600))
def test_pace_is_positive(distance_km: float, minutes: float) -> None:
    assert pace(distance_km, minutes) > 0

def shout(text: str) -> str:
    return text.upper() + "!"

@given(text=st.text())
def test_shout_is_idempotent(text: str) -> None:
    assert shout(shout(text)) == shout(text)
