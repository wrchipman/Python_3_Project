# Concurrency decision

The import pipeline uses asyncio from here on. On 20 files of 5,000 rows the four
runs measured 3.80 s synchronous, 2.67 s threaded, 1.25 s multiprocess and
2.76 s asyncio. Multiprocessing was fastest because parsing is CPU-bound, but it
starts worker processes and pickles every result back. The pipeline is chosen for
the I/O-bound side of the job (slow statement sources, and later network and
database calls): asyncio overlaps those waits, and gives per-file timeouts,
cancellation and error grouping on one thread. The cost is that parsing still
runs one piece at a time.
