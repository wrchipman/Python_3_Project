`fare(1, peak=False)` is a miss: a keyword argument builds a different cache key
from the positional call, even though the function receives the same values. That
extra entry fills the cache, so `fare(3, True)` evicts `fare(2, False)`, and the
last call misses again.
