# Unrepaired totals were about 2000 of 4000 (see a3_before.out.txt).
# Bug 1: post made a new Lock on every call, so no two threads ever shared one.
# Bug 2: post read the total before taking the lock, so the value written was stale.
# Bug 3: post_bulk used no lock at all.
import threading
import time

from driver import tally


class Ledger:
    def __init__(self):
        self.entries = 0
        self._guard = threading.Lock()

    def post(self, count):
        with self._guard:
            current = self.entries
            time.sleep(0)
            self.entries = current + count

    def post_bulk(self, count):
        with self._guard:
            current = self.entries
            time.sleep(0)
            self.entries = current + count


for _ in range(5):
    print(tally(Ledger))
