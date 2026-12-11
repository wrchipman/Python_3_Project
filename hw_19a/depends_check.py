"""What the first mistake does: Depends() given an instance instead of a function."""

from fastapi import Depends, FastAPI


class NoteStore:
    pass


def get_notes() -> NoteStore:
    return NoteStore()


app = FastAPI()
try:

    @app.get("/notes")
    def read(notes: NoteStore = Depends(get_notes())) -> None:
        pass

    print("registered without error")
except Exception as exc:
    print(type(exc).__name__, exc)
