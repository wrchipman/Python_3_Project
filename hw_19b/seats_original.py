import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import JSONResponse


SEATS: dict[str, str] = {}

class SeatTakenError(Exception):
    def __init__(self, seat: str) -> None:
        super().__init__(seat)
        self.seat = seat

async def seat_taken(request: Request, exc: SeatTakenError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": f"Seat {exc.seat} is taken"})

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    SEATS.update({"A1": "free", "A2": "taken"})
    yield
    SEATS.clear()

router = APIRouter()
router.add_exception_handler(SeatTakenError, seat_taken)

@router.get("/seats/{seat}")
async def read_seat(seat: str) -> dict[str, str]:
    time.sleep(1)
    if SEATS[seat] == "taken":
        raise SeatTakenError(seat)
    return {"seat": seat}

app = FastAPI(lifespan=lifespan())
app.include_router(router)
