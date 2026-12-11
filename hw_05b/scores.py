"""An arcade high-score board driven by send, throw and close."""

from collections.abc import Generator


def high_scores(limit: int) -> Generator[list[int], int, None]:
    board: list[int] = []
    try:
        while True:
            try:
                score = yield list(board)
            except ValueError:
                board = []
            else:
                board = sorted([*board, score], reverse=True)[:limit]
    finally:
        print("board closed")
