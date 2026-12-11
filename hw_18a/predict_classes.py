from datetime import date

from fastapi import FastAPI

app = FastAPI()


@app.get("/classes/{class_id}")
def read_class(class_id: int, spots: int = 1, waitlist: bool = False):
    return {"class_id": class_id, "spots": spots, "waitlist": waitlist}


@app.get("/classes/today")
def todays_classes(day: date | None = None):
    return {"day": day}
