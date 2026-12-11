`describe(True)` is not "whole number" because singledispatch picks the most
specific registered class in the value's MRO, and `bool` comes before `int`.

Note: `logged.py` ends with the deliberately wrong call, as the exercise asks, so
importing it runs `area(2, "3")` once (which returns `"33"`) before anything else.
