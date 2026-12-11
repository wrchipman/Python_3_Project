Predictions for stamps_original.py: `mine tag`, then `stamp`, then the last line
raises `AttributeError: __delete__`.

Stamp defines only `__get__`, so assigning put `"mine"` in the instance dictionary
and `del` removes that entry, uncovering the descriptor again. Tag defines
`__set__`, which makes it a data descriptor: nothing was stored on the instance,
and `del` is routed to the descriptor, which has no `__delete__`.
