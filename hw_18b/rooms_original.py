from fastapi import APIRouter, FastAPI, HTTPException
from pydantic import BaseModel

ROOMS = {
    101: {"number": 101, "floor": 1, "rate": 120.0, "housekeeping_code": "H-9"},
    205: {"number": 205, "floor": 2, "rate": 150.0, "housekeeping_code": "H-4"},
}


class RoomOut(BaseModel):
    number: int
    floor: int
    rate: float


router = APIRouter()


@router.get("/rooms/{number}", response_model=RoomOut)
def read_room(number: int):
    return ROOMS.get(number)


@router.get("/rooms/cheapest")
def cheapest_room():
    return min(ROOMS.values(), key=lambda room: room["rate"])


app = FastAPI()
