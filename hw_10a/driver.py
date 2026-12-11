import threading


def post_ones(ledger, count):
    for _ in range(count):
        ledger.post(1)


def post_bulks(ledger, count):
    for _ in range(count):
        ledger.post_bulk(1)


def tally(ledger_class):
    ledger = ledger_class()
    for target in (post_ones, post_bulks):
        threads = [threading.Thread(target=target, args=(ledger, 1000)) for _ in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
    return ledger.entries
