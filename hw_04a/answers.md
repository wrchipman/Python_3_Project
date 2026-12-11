- `__init__` and `add` had no annotations (`no-untyped-def`). Annotate every parameter and return.
- `json.loads` returns `Any`, which leaked through both float returns (`no-any-return`).
  Hold it as `object` and narrow with `isinstance`.
- `bool` is a subclass of `int`, so reject `true` and `false` before accepting a number.
