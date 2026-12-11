import unittest
from datetime import date

from recipe_box import add_recipe, open_box, quickest, recipes_using

DAY = date(2026, 3, 9)


class RecipeBoxTest(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = open_box(":memory:")
        self.addCleanup(self.conn.close)

    def add_flatbread(self) -> bool:
        parts = [("flour", "300 g"), ("water", "200 ml")]
        return add_recipe(self.conn, "r1", "Flatbread", 20, DAY, parts)

    def test_successful_add(self) -> None:
        self.assertTrue(self.add_flatbread())

    def test_failed_add_saves_nothing(self) -> None:
        self.assertFalse(add_recipe(self.conn, "r2", "Air", 0, DAY, [("air", "1")]))
        for table in ("recipes", "ingredients"):
            count = self.conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            self.assertEqual(count, 0)

    def test_quickest(self) -> None:
        self.add_flatbread()
        self.assertEqual(quickest(self.conn, 30), ["Flatbread"])

    def test_recipes_using(self) -> None:
        self.add_flatbread()
        self.assertEqual(recipes_using(self.conn, "flour"), ["Flatbread"])


if __name__ == "__main__":
    unittest.main()
