class NoteIn(BaseModel):
    id: int
    text: str

def get_notes() -> NoteStore:
    return NoteStore("data/notes.db")

def check_key(x_note_key: str = Header(...)) -> None:
    if x_note_key != os.environ.get("NOTE_KEY", ""):
        raise HTTPException(status_code=403, detail="Wrong key")

@app.get("/notes/{note_id}")
def read_note(note_id: int, notes: NoteStore = Depends(get_notes())) -> dict[str, str]:
    return {"text": notes.read(note_id)}

@app.post("/notes", status_code=201, dependencies=[Depends(check_key)])
def add_note(body: NoteIn, notes: NoteStore = Depends(get_notes)) -> dict[str, int]:
    return {"id": notes.add(body.id, body.text)}

@app.delete("/notes/{note_id}")
def remove_note(note_id: int, notes: NoteStore = Depends(get_notes)) -> None:
    notes.remove(note_id)
