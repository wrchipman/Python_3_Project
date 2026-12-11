Fix them in the order they surface (see the a2 outputs):

1. `router.add_exception_handler`: AttributeError at import; routers have no such
   method. Register the handler on the app.
2. `lifespan=lifespan()`: next, importing fails with a TypeError, because the function
   is called with no `app` argument. Pass `lifespan`.
3. `exc: SeatTakenError`: runs, but `mypy --strict` rejects the registration because
   a handler must accept `Exception`.
4. `time.sleep(1)` inside `async def`: nothing is reported; every other request waits.
   Use `await asyncio.sleep(1)`.
