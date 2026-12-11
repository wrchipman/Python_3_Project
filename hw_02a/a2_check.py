from a2_fixed import convert_all, last_entry

reveal_type(last_entry(["a", "b"]))
last_entry([1, 2]).upper()  # must be flagged
reveal_type(convert_all(["a", "bb"], len))
