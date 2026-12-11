import unittest

from packing import PackingList


class PackingListTest(unittest.TestCase):
    def test_nested_loop_gives_nine_pairs(self) -> None:
        packing = PackingList(["tent", "stove", "map"])
        pairs = [(a, b) for a in packing for b in packing]
        self.assertEqual(len(pairs), 9)

    def test_empty_list_ends_quietly(self) -> None:
        self.assertEqual(list(PackingList([])), [])


if __name__ == "__main__":
    unittest.main()
