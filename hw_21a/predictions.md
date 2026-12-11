`test_rise` alone: flour in, dough mixed, oven on, rising, oven off, dough binned,
flour out.

Whole file: "flour in" once, "dough mixed" twice, "oven on" twice; the last line is
"flour out".

- flour is module-scoped, so it is built once for the file and torn down at the end.
- dough is function-scoped and two tests ask for it.
- oven is function-scoped and two tests ask for it.
