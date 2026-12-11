from limits import read_limits
from tides import TideTable

table = TideTable("Dover")
print(table.load_high('{"high": 6.2}'))
print(read_limits('{"temp": 24, "humidity": 60.5}'))
for bad in (
    lambda: table.load_high('{"high": true}'),
    lambda: read_limits("[1, 2]"),
    lambda: read_limits('{"temp": true}'),
):
    try:
        bad()
    except ValueError as exc:
        print("ValueError:", exc)
