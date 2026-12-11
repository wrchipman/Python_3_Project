import unittest

from scores import high_scores


class HighScoresTest(unittest.TestCase):
    def test_example(self) -> None:
        board = high_scores(2)
        self.assertEqual(next(board), [])
        self.assertEqual(board.send(50), [50])
        self.assertEqual(board.send(70), [70, 50])
        self.assertEqual(board.send(60), [70, 60])
        self.assertEqual(board.throw(ValueError), [])
        self.assertEqual(board.send(10), [10])
        board.close()  # prints "board closed"


if __name__ == "__main__":
    unittest.main()
