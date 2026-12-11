import unittest

from ttl_cache import TtlCache


class TtlCacheTest(unittest.TestCase):
    def setUp(self) -> None:
        self.now = 0.0
        self.value = 1.0
        self.calls = 0
        self.cache = TtlCache(30, clock=lambda: self.now)

    def fetch(self) -> float:
        self.calls += 1
        return self.value

    def test_fresh_then_stale(self) -> None:
        self.assertEqual(self.cache.get_or_fetch("a", self.fetch), 1.0)
        self.now, self.value = 10, 2.0
        self.assertEqual(self.cache.get_or_fetch("a", self.fetch), 1.0)
        self.assertEqual(self.calls, 1)
        self.now = 31
        self.assertEqual(self.cache.get_or_fetch("a", self.fetch), 2.0)
        self.assertEqual(self.calls, 2)

    def test_keys_age_separately(self) -> None:
        self.cache.get_or_fetch("a", self.fetch)
        self.now = 20
        self.cache.get_or_fetch("b", self.fetch)
        self.now = 35
        self.cache.get_or_fetch("a", self.fetch)  # stale
        self.cache.get_or_fetch("b", self.fetch)  # still fresh
        self.assertEqual(self.calls, 3)

    def test_failing_fetch_stores_nothing(self) -> None:
        def broken() -> float:
            raise RuntimeError("down")

        with self.assertRaises(RuntimeError):
            self.cache.get_or_fetch("a", broken)
        self.assertEqual(self.cache.get_or_fetch("a", self.fetch), 1.0)
        self.assertEqual(self.calls, 1)


if __name__ == "__main__":
    unittest.main()
