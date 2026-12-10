# Security audit

## SQL injection

**Finding:** no issue found.

**Verified by:** searching `src/dashboard/db/` for f-strings holding SQL,
`.format(`, `%` formatting, string joining and `text(`:

    grep -rnE "text\(|f\"[^\"]*(SELECT|INSERT|UPDATE|DELETE|PRAGMA)|\.format\(|% \(|\" ?\+ " src/dashboard/db/

The one hit is `read_text(` loading `schema.sql`. There are no SQLAlchemy
`text()` calls. `raw_access.py` passes every value through `?` placeholders and a
test fails if an f-string reaches `execute`.

## Path traversal

**Finding:** `POST /import` saved uploads under the client's file name, so
`../escape.csv` was written outside the temporary directory (reproduced).

**Fix:** `sanitize_filename` in `src/dashboard/security.py` checks every upload
name before anything is saved; a bad name gets a 400. The migration script takes
no file name from outside, and still passes each name through the same function.

**Verified by:** uploading a file named `../escape.csv` to a running server
(400, nothing written), and calling `sanitize_filename("../accounts.json")`
(raises `ValueError`).

## Timing attack

**Finding:** `verify_api_key` compared the key with `!=`, which stops at the first
different character.

**Fix:** both values are compared as bytes with `secrets.compare_digest`. The
expected key is read with `os.environ["DASHBOARD_API_KEY"]`, so an unset variable
is now a 500.

**Verified by:** unit tests for the right key, a wrong key and a non-ASCII key. No
key is stored in the project: `git grep -n "<the key you used>" $(git rev-list --all)`
(the value used for manual checks) finds nothing in any commit, and the working
tree holds no `.env` file.

## Unsafe deserialization

**Finding:** no issue found.

**Verified by:** `grep -rnE "\b(pickle|eval|exec)\b" src scripts` has no hits.
The project reads CSV and JSON, which are data only, so it never needed a format
or a function that can run code.

## Dependency vulnerabilities

**Finding:** no known vulnerabilities, so nothing to upgrade or accept.

**Verified by:** `pip-audit` in the project's virtual environment on 2026-12-10.
Report before and after: `No known vulnerabilities found` (the project itself is
skipped because it is not on PyPI).
