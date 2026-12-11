import threading
import time

class Ledger:
    def __init__(self):
        self.entries = 0

    def post(self, count):
        guard = threading.Lock()
        current = self.entries
        time.sleep(0)
        with guard:
            self.entries = current + count

    def post_bulk(self, count):
        current = self.entries
        time.sleep(0)
        self.entries = current + count
