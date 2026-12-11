from permits import DayPass, Permit

permit: Permit = DayPass(1)
permit.days_left = 5  # mypy must report this
