"""Two leaks: a stored bound method, and a stored exception with its traceback."""

import gc
import sys
from collections.abc import Callable


class Panel:
    def __init__(self, label: str) -> None:
        self.label = label

    def refresh(self) -> None:
        print("refresh", self.label)


class Controller:
    def __init__(self, keep_traceback: bool) -> None:
        self.listeners: list[Callable[[], None]] = []
        self.failures: list[object] = []
        self._keep_traceback = keep_traceback  # True is the leaking stage 1

    def subscribe(self, callback: Callable[[], None]) -> None:
        self.listeners.append(callback)

    def unsubscribe(self, callback: Callable[[], None]) -> None:
        if callback in self.listeners:
            self.listeners.remove(callback)

    def read_rows(self, rows: list[str]) -> float | None:
        table = [row.split(",") for row in rows]
        try:
            return float(table[0][1])
        except ValueError as exc:
            self.failures.append(exc if self._keep_traceback else str(exc))
            return None


def count_live(cls: type) -> int:
    return sum(1 for obj in gc.get_objects() if isinstance(obj, cls))


def experiment(stage: int) -> None:
    print(f"--- stage {stage}")
    controller = Controller(keep_traceback=stage == 1)
    panel = Panel("hall")
    controller.subscribe(panel.refresh)
    if stage == 2:
        controller.unsubscribe(panel.refresh)
    del panel
    gc.collect()
    print("live panels:", count_live(Panel))

    controller.read_rows(["a,oops"])
    failure = controller.failures[0]
    if isinstance(failure, BaseException):
        trace = failure.__traceback__
        assert trace is not None
        print("table still reachable:", trace.tb_frame.f_locals["table"])
    else:
        print("failures[0] is a", type(failure).__name__, "->", failure)


if __name__ == "__main__":
    experiment(int(sys.argv[1]))
