# PERFORMANCE NOTES

Measured in a 4-core Linux VM, Python 3.11, SQLite file database. Times will differ
on another machine.

## 1. Import pipeline: top three lines, before and after

`kernprof -l -v` on 4 of the 20 sample files (20,000 rows); all 20 are too slow to run
under the line profiler here. line_profiler 5 does not count time a coroutine spends
suspended, so `import_statements_async` alone shows only the `account_id` loop. The
cost is in the worker thread, so the repository and query functions were marked too.

Before (`queries._add`, called once per row):

| Line | Share |
| --- | --- |
| `session.get(CategoryModel, transaction.category)` | 48.1% |
| `session.flush()` | 41.7% |
| `transaction_to_model(transaction)` | 6.3% |

Fix: `add_batch` looks up all categories once, then adds and commits all rows together.

After (`SqlAlchemyTransactionRepository.add_batch`):

| Line | Share |
| --- | --- |
| `session.commit()` | 51.4% |
| `session.add_all(transaction_to_model(...))` | 48.2% |
| the category-name set | 0.2% |

Wall time without the profiler, all 20 files (100,000 rows): **71.1 s before, 11.0 s
after** (three runs after: 10.98, 10.97, 11.18; one run before).

## 2. Memory: current and peak at two sizes

`tracemalloc` around the import, after the fix:

| Dataset | Rows | Current | Peak |
| --- | --- | --- | --- |
| sample (20 files) | 100,000 | 49.5 MB | 305.6 MB |
| sample twice (40 files) | 200,000 | 98.0 MB | 611.2 MB |

Both grow in step with the input. Current is the returned list of transactions; the
peak adds the file texts and one database model per row, all held at once. That is
expected for an importer that returns everything, and it sets the limit on input
size. `count_live_accounts()` after the import reported 1, the measuring script's own
account, so `AccountCache` keeps none alive.

## 3. Endpoint cache: median latency before and after

20 identical `GET /accounts/{id}/transactions` against uvicorn, 5,000 rows:
**164.0 ms before, 9.8 ms after** (the first request, a miss, is about 145 ms).

The cache holds 128 responses and drops the least recently used. `POST
.../transactions` and `POST /import` clear that account's entries. It is per process,
and a GET running at the same moment as a POST could still store the older list.

## 4. Native extensions: where one could apply

The one candidate is turning many CSV rows into validated values, which is plain
CPU work in a loop. It would qualify only if a profile showed that this loop, not the
database or file reads, dominated the import. Today the database does, and a faster
library or a batched query is the cheaper answer. An extension would also have to be
built for every platform the project ships to.
