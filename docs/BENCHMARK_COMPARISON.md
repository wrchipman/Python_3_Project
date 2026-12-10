# Import benchmark comparison

20 files of 5,000 rows, 0.05 s simulated latency per file, 4 workers, Python 3.11 on a 4-core Linux VM.

## The pickling failure

Passing a `threading.Lock` into the worker call raised
`TypeError: cannot pickle '_thread.lock' object`. A lock is state inside one
running process (who holds it, who is waiting). There are no bytes that would
mean the same lock in another process, so pickle refuses to send it. Only the
file path crosses now, and the worker opens the file itself.

## Timings

| Importer | Time |
|---|---|
| Synchronous | 3.80 s |
| Threaded | 2.67 s |
| Multiprocess | 1.25 s |
| Asyncio | 2.76 s |

## Conclusion

Reading is I/O-bound: the 20 waits cost 1 s in the synchronous run, and threads
overlap them. Parsing and validating are CPU-bound and are most of the time.
Threads cannot run that Python code in parallel, so the threaded gain is about
the size of the waiting. Processes each have their own interpreter, so they
overlap the work as well as the waiting and finish fastest, even after paying to
start workers and pickle the results back.

Asyncio lands next to threads (2.76 s against 2.67 s) for the same reason: it
overlaps the I/O-bound waiting and does the CPU-bound parsing one piece at a
time. Here it was not faster than threads; the two are within noise of each other.
