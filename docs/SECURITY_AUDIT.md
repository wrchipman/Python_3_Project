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
