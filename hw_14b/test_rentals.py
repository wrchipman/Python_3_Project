import importlib
import os
import sqlite3
import tempfile
import unittest

# RENTALS=rentals_original runs the same tests against the flawed code.
rentals = importlib.import_module(os.environ.get("RENTALS", "rentals"))


class RentalTest(unittest.TestCase):
    def setUp(self) -> None:
        handle, self.path = tempfile.mkstemp(suffix=".db")
        os.close(handle)
        self.first = sqlite3.connect(self.path)
        self.first.execute("CREATE TABLE rentals (bike_id TEXT, rider TEXT, day TEXT)")
        self.first.commit()
        self.second = sqlite3.connect(self.path)

    def tearDown(self) -> None:
        self.first.close()
        self.second.close()
        os.remove(self.path)

    def test_quote_in_name(self) -> None:
        rentals.rent_bike(self.first, "b1", "O'Brien", "2026-03-09")
        self.assertEqual(len(rentals.rentals_for(self.first, "O'Brien")), 1)

    def test_second_connection_sees_the_rental(self) -> None:
        rentals.rent_bike(self.first, "b2", "Kim", "2026-03-09")
        self.assertEqual(len(rentals.rentals_for(self.second, "Kim")), 1)


if __name__ == "__main__":
    unittest.main()
