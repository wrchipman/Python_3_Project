# Release checklist, 2.0.0

Run from a fresh clone with a new virtual environment and an empty database, on Linux
with Python 3.11.18. Result: eight areas pass; the last one is only partly done.

| # | Check | Command | Expected | Got | |
| --- | --- | --- | --- | --- | --- |
| 1 | Strict type checking | `mypy --strict src tests` | no issues | no issues in 70 files | pass |
| 2 | Descriptor, registry, caching, serialization | `pytest tests/test_validators.py tests/test_registry_net_worth.py tests/test_cache.py tests/test_serialization_retry.py tests/test_serialization_properties.py tests/test_account_collection.py` | all pass | 30 passed | pass |
| 3 | Concurrent import writes through the repository | `pytest tests/test_importing_async.py tests/test_import_pipeline.py` | all pass | 7 passed | pass |
| 4 | Migrations on an empty database | `alembic upgrade head`, `alembic check` | upgrades; no new operations | upgraded to 260b9b8d0e32; none detected | pass |
| 5 | Every API route on a running server | requests against `dashboard serve` | 200 for valid calls; 404 unknown account; 403 wrong key; 422 missing key or half a date range; 400 for a `../` file name | as expected; import and range query returned the new rows | pass |
| 6 | Security checks run again | search for f-string SQL; search `.py` files for pickle, eval, exec; `git ls-files` and `git grep` for secrets; `pip-audit` | nothing found | nothing found; `pip-audit` clean (cannot audit this unpublished package itself) | pass |
| 7 | Full CI commands | `pytest`, `mypy --strict src tests`, `ruff check .` | all pass | 118 passed (sample data present); mypy and ruff clean. Run locally, not on GitHub | pass |
| 8 | Performance | import of 100,000 rows; 20 list requests over 5,000 rows | near 11.0 s and 9.8 ms | 10.8 s and 9.8 ms | pass |
| 9a | Command line and wheel | `python -m build`, install the wheel in a new environment, `dashboard --help` | three commands | three commands; wheel holds `dashboard/db/` | pass |
| 9b | Docker image builds and runs | `docker build`, `docker run` | serves `/docs`, data survives a new container | **not run: no Docker available** | not done |

Still to do on a machine with GitHub and Docker: row 9b, a CI run on GitHub, the pull
request and its self-review, and publishing to TestPyPI.
