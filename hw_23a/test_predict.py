from hypothesis import given, strategies as st

@given(st.integers())
def test_a(n):
    assert n < 1000

@given(st.text())
def test_b(s):
    assert len(s) < 3

@given(st.integers(min_value=0, max_value=10), st.integers(min_value=0, max_value=10))
def test_c(a, b):
    assert a + b < 15

@given(st.lists(st.sampled_from(["fish", "veg", "chicken"])))
def test_d(xs):
    assert len(xs) < 3
