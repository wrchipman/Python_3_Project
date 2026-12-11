# Triage of requirements-old.txt (audited 2026-12-10)

Findings change as advisories are published, so a later run can differ.

## Before: 3 packages flagged (pip-audit counted 33 rows, with repeats)

| Package | Pinned | Newest fix version listed |
|---|---|---|
| flask | 1.0 | 3.1.3 |
| jinja2 | 2.10 | 3.1.6 |
| werkzeug | 0.16.1 | 3.1.9 |

## pip show (old pins installed)

| Package | Requires | Required-by |
|---|---|---|
| Jinja2 2.10 | MarkupSafe | Flask |
| Werkzeug 0.16.1 | (nothing) | Flask |

## After: requirements-new.txt

`No known vulnerabilities found`. Nothing remains to justify.

## Full "before" report

```
Found 33 known vulnerabilities in 3 packages
Name     Version ID              Fix Versions
-------- ------- --------------- ------------
flask    1.0     PYSEC-2023-62   2.2.5,2.3.2
flask    1.0     PYSEC-2023-62   2.2.5,2.3.2
flask    1.0     PYSEC-2026-2151 3.1.3
flask    1.0     PYSEC-2026-2151 3.1.3
jinja2   2.10    PYSEC-2021-66   2.11.3
jinja2   2.10    PYSEC-2019-217  2.10.1
jinja2   2.10    PYSEC-2019-217  2.10.1
jinja2   2.10    PYSEC-2021-66   2.11.3
jinja2   2.10    PYSEC-2026-1473 3.1.3
jinja2   2.10    PYSEC-2026-1474 3.1.4
jinja2   2.10    PYSEC-2026-1475 3.1.5
jinja2   2.10    PYSEC-2026-1471 3.1.6
jinja2   2.10    PYSEC-2026-1473 3.1.3
jinja2   2.10    PYSEC-2026-1471 3.1.6
jinja2   2.10    PYSEC-2026-1474 3.1.4
jinja2   2.10    PYSEC-2026-1475 3.1.5
werkzeug 0.16.1  PYSEC-2022-203  2.1.1
werkzeug 0.16.1  PYSEC-2023-57   2.2.3
werkzeug 0.16.1  PYSEC-2023-58   2.2.3
werkzeug 0.16.1  PYSEC-2023-58   2.2.3
werkzeug 0.16.1  PYSEC-2023-57   2.2.3
werkzeug 0.16.1  PYSEC-2023-221  2.3.8,3.0.1
werkzeug 0.16.1  PYSEC-2026-2043 3.0.3
werkzeug 0.16.1  PYSEC-2026-2045 3.0.6
werkzeug 0.16.1  PYSEC-2026-2046 3.1.4
werkzeug 0.16.1  PYSEC-2026-2044 3.1.5
werkzeug 0.16.1  PYSEC-2026-2320 3.1.6
werkzeug 0.16.1  PYSEC-2026-2045 3.0.6
werkzeug 0.16.1  PYSEC-2026-2043 3.0.3
werkzeug 0.16.1  PYSEC-2026-2046 3.1.4
werkzeug 0.16.1  PYSEC-2026-2044 3.1.5
werkzeug 0.16.1  PYSEC-2026-2320 3.1.6
werkzeug 0.16.1  PYSEC-2026-4312 3.1.9
```
