- Leak 1: the `listeners` list holds the bound method, and the bound method holds
  the panel.
- Leak 2: the exception saved in `failures` holds its traceback, the traceback
  holds the frame of `read_rows`, and the frame holds `table`.
