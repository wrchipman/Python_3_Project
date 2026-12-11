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


# Cured: /rooms/cheapest answered 422 because /rooms/{number} was registered first.
# Cured: cheapest leaked housekeeping_code (no response_model).
@router.get("/rooms/cheapest", response_model=RoomOut)
def cheapest_room():
    return min(ROOMS.values(), key=lambda room: room["rate"])


@router.get("/rooms/{number}", response_model=RoomOut)
def read_room(number: int):
    # Cured: an unknown number answered 500 instead of 404.
    if number not in ROOMS:
        raise HTTPException(status_code=404, detail="No such room")
    return ROOMS.get(number)


app = FastAPI()
# Cured: every route answered 404 because the router was never included.
app.include_router(router)
