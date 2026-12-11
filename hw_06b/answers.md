- The empty string: `nmae="json"` was swallowed by `**kwargs`, so `name` kept its
  default of `""` and JsonPlugin was filed under it.
- The change that makes the misspelling loud is passing `**kwargs` on to
  `super().__init_subclass__`; `object` rejects unknown keywords. Fixing the
  spelling alone would hide the flaw, not remove it.
