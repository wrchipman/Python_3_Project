"""The corrected service. NoteStore and the app object are added so that it runs."""

import os

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

NOTES: dict[int, str] = {}


class NoteStore:
    def __init__(self, path: str) -> None:
        self.path = path

    def read(self, note_id: int) -> str:
        if note_id not in NOTES:
            raise HTTPException(status_code=404, detail="No such note")
        return NOTES[note_id]

    def add(self, note_id: int, text: str) -> int:
        NOTES[note_id] = text
        return note_id

    def remove(self, note_id: int) -> None:
        NOTES.pop(note_id, None)


app = FastAPI()


# Input schema: the client no longer sends the id, so it cannot overwrite a note.
class NoteIn(BaseModel):
    text: str


# Environment: the database path comes from NOTE_DB.
def get_notes() -> NoteStore:
    return NoteStore(os.environ.get("NOTE_DB", "data/notes.db"))


def check_key(x_note_key: str = Header(...)) -> None:
    expected = os.environ.get("NOTE_KEY")
    # With a "" default, an empty header matched when NOTE_KEY was unset.
    if not expected or x_note_key != expected:
        raise HTTPException(status_code=403, detail="Wrong key")


# Depends: pass the function, not the result of calling it.
@app.get("/notes/{note_id}")
def read_note(note_id: int, notes: NoteStore = Depends(get_notes)) -> dict[str, str]:
    return {"text": notes.read(note_id)}


@app.post("/notes", status_code=201, dependencies=[Depends(check_key)])
def add_note(body: NoteIn, notes: NoteStore = Depends(get_notes)) -> dict[str, int]:
    new_id = max(NOTES, default=0) + 1
    return {"id": notes.add(new_id, body.text)}


# Key check: deleting changes data, so it needs the key too.
@app.delete("/notes/{note_id}", status_code=204, dependencies=[Depends(check_key)])
def remove_note(note_id: int, notes: NoteStore = Depends(get_notes)) -> None:
    notes.remove(note_id)
