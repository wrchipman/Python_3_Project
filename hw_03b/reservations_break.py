from reservations import Reservation

r = Reservation(guest="Ana", nights=2)
Reservation("Ana", 2)  # positional call on a kw_only class
r.nights = 3  # assignment to a frozen field
r.floor = 2  # new attribute on a slots class
