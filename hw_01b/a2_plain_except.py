"""The acceptance experiment: one handler changed to a plain except."""

from a2_check_rows import BAD, validate_rows

try:
    validate_rows(BAD)
except LookupError:
    print("never reached: the group is not itself a LookupError")
