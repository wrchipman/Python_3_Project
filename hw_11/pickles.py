# Predictions -> results (see a4.out.txt):
#   lambda               fail PicklingError -> same
#   top-level def        works              -> same
#   nested def           fail AttributeError -> same (3.11)
#   open file            fail TypeError     -> same
#   dict of lists        works              -> same
#   object holding Lock  fail TypeError     -> same
# A common wrong guess is PicklingError for the nested function: pickle stores a
# function by name, and on 3.11 failing to look that name up raises AttributeError.
import pickle
import threading


def top_level():
    pass


class Holder:
    def __init__(self):
        self._lock = threading.Lock()


def outer():
    def inner():
        pass

    return inner


class RoomLog:
    def __init__(self):
        self.names = []
        self._lock = threading.Lock()

    def __getstate__(self):
        state = self.__dict__.copy()
        del state["_lock"]
        return state

    def __setstate__(self, state):
        self.__dict__.update(state)
        self._lock = threading.Lock()


if __name__ == "__main__":
    with open("pickles.py") as handle:
        cases = [
            ("lambda", lambda: None),
            ("top-level def", top_level),
            ("nested def", outer()),
            ("open file", handle),
            ("dict of lists", {"a": [1, 2]}),
            ("object holding a Lock", Holder()),
        ]
        for label, value in cases:
            try:
                pickle.dumps(value)
                print(f"{label}: works")
            except Exception as exc:
                print(f"{label}: {type(exc).__name__}")

    log = RoomLog()
    log.names.append("Ana")
    copy = pickle.loads(pickle.dumps(log))
    print(copy.names == log.names, copy is not log, copy._lock is not log._lock)
    print(copy._lock.acquire(blocking=False))
    copy.names.append("Raj")
    print(log.names, copy.names)
