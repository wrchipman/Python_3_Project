from fastapi import FastAPI, Query

app = FastAPI()

ITEMS = ["rice", "beans", "flour", "oats", "lentils", "pasta"]


# The fixed path was registered after /items/{item_id}, which captured "low".
@app.get("/items/low")
def low_items():
    return {"low": ["flour", "oats"]}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}


@app.get("/items")
# limit was declared str, so the slice arithmetic failed.
def list_items(limit: int = 3,
               # page had no lower bound, so 0 got through to the code.
               page: int = Query(1, ge=1)):
    start = (page - 1) * limit
    return {"items": ITEMS[start : start + limit]}
