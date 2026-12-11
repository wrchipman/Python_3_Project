import os

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel


PLANTS = {1: "Fern", 2: "Basil"}

class PlantStore:
    def __init__(self, path: str) -> None:
        self.path = path

    def name_of(self, plant_id: int) -> str:
        return PLANTS[plant_id]

    def add(self, name: str) -> int:
        new_id = max(PLANTS) + 1
        PLANTS[new_id] = name
        return new_id

class PlantIn(BaseModel):
    name: str
    size: int

class PlantOut(BaseModel):
    id: int
    name: str

def plant_path() -> str:
    return os.environ.get("PLANT_DB", "data/plants.db")

def get_store(path: str = Depends(plant_path)) -> PlantStore:
    return PlantStore(path)

def require_swap_key(x_swap_key: str = Header(...)) -> None:
    if x_swap_key != os.environ.get("SWAP_KEY"):
        raise HTTPException(status_code=403, detail="Wrong key")

app = FastAPI()

@app.get("/plants/{plant_id}")
def read_plant(plant_id: int, store: PlantStore = Depends(get_store)) -> dict[str, str]:
    return {"name": store.name_of(plant_id), "db": store.path}

@app.get("/plants")
def list_plants(limit: int = 10) -> list[str]:
    return list(PLANTS.values())[:limit]

@app.post("/plants", response_model=PlantOut, status_code=201, dependencies=[Depends(require_swap_key)])
def add_plant(body: PlantIn, store: PlantStore = Depends(get_store)) -> PlantOut:
    new_id = store.add(body.name)
    return PlantOut(id=new_id, name=body.name)
