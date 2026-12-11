The original was its own iterator, so one position was shared by every loop and the
list could only be walked once. `PackingList` is now the container and hands out a new
`PackingCursor` per loop. The cursor raises `StopIteration` so no `IndexError` escapes.
