from fastapi import FastAPI

app = FastAPI()

ITEMS = ["rice", "beans", "flour", "oats", "lentils", "pasta"]


@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}


@app.get("/items/low")
def low_items():
    return {"low": ["flour", "oats"]}


@app.get("/items")
def list_items(limit: str = "3", page: int = 1):
    start = (page - 1) * limit
    return {"items": ITEMS[start : start + limit]}
