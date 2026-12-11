import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import JSONResponse


SEATS: dict[str, str] = {}

class SeatTakenError(Exception):
    def __init__(self, seat: str) -> None:
        super().__init__(seat)
        self.seat = seat

# The signature must accept Exception; narrow inside.
async def seat_taken(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, SeatTakenError):
        raise exc
    return JSONResponse(status_code=409, content={"detail": f"Seat {exc.seat} is taken"})

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    SEATS.update({"A1": "free", "A2": "taken"})
    yield
    SEATS.clear()

router = APIRouter()

@router.get("/seats/{seat}")
async def read_seat(seat: str) -> dict[str, str]:
    # time.sleep blocked the whole event loop.
    await asyncio.sleep(1)
    if SEATS[seat] == "taken":
        raise SeatTakenError(seat)
    return {"seat": seat}

# Pass the function itself; FastAPI calls it.
app = FastAPI(lifespan=lifespan)
app.include_router(router)
# Handlers are registered on the app; a router has no add_exception_handler.
app.add_exception_handler(SeatTakenError, seat_taken)
