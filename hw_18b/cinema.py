from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

SHOWS = {
    "m1": {"id": "m1", "title": "Night Train", "minutes": 98,
           "seats_left": 12, "projector_notes": "bulb due"},
}


class ShowOut(BaseModel):
    id: str
    title: str
    minutes: int


app = FastAPI()


@app.get("/shows/{show_id}", response_model=ShowOut)
def read_show(show_id: str):
    show = SHOWS.get(show_id)
    if show is None:
        raise HTTPException(status_code=404, detail="No such show")
    return show


@app.get("/shows")
def search_shows(
    max_minutes: Annotated[int, Query(ge=60, le=240)] = 180,
    title: str | None = None,
):
    return [
        show["title"]
        for show in SHOWS.values()
        if show["minutes"] <= max_minutes
        and (title is None or title in show["title"])
    ]
