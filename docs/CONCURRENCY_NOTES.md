# Concurrency notes

| Operation | Class | Where the time goes |
|---|---|---|
| Reading a statement file | I/O-bound | Waiting on the slow source; the processor is idle. |
| Parsing a row | CPU-bound | Working: splitting text into fields in Python. |
| Validating a Transaction | CPU-bound | Working: converting and checking values. |
| Writing results to storage | I/O-bound | Waiting for the disk or database to accept the data. |
