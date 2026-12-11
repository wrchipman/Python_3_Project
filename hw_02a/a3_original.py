from typing import Callable, TypeVar

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


def second_to_last(items: list[A]) -> A:
    return items[-2]


def run_all(items: list[B], action: Callable[[B], C]) -> list[C]:
    return [action(item) for item in items]


def either(x: A, y: A) -> A:
    return x


marks = [88, 92, 75]
words = ["tin", "jar", "lid"]
reveal_type(second_to_last(marks))
reveal_type(run_all(words, len))
reveal_type(run_all(marks, str))
reveal_type(either(words[0], marks[0]))
run_all(marks, str.upper)
