ruff: `I001` unsorted imports and `F401` unused `os` (both autofixed), `B006` mutable
default list, `E722` bare `except`.

mypy: `import-untyped` for `humanfriendly` (per-module override in `pyproject.toml`)
and `no-untyped-def` (annotate the signature).
