"""Small notes API: token auth, ownership checks and input validation."""
import hmac
import os
from itertools import count

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field


class Note(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=500)


def create_app(tokens=None):
    """tokens maps API token -> user name. Defaults to the API_TOKENS variable."""
    if tokens is None:
        pairs = os.environ.get("API_TOKENS", "").split(",")
        tokens = dict(p.split(":", 1) for p in pairs if ":" in p)
    app = FastAPI(title="Secure notes")
    notes, ids = {}, count(1)

    def current_user(authorization: str = Header(default="")):
        supplied = authorization.removeprefix("Bearer ").encode()
        for token, user in tokens.items():
            if hmac.compare_digest(token.encode(), supplied):
                return user
        raise HTTPException(401, "invalid token")

    @app.post("/notes", status_code=201)
    def add(note: Note, user: str = Depends(current_user)):
        note_id = next(ids)
        notes[note_id] = (user, note.text)
        return {"id": note_id}

    @app.get("/notes/{note_id}")
    def read(note_id: int, user: str = Depends(current_user)):
        owner, text = notes.get(note_id, (None, None))
        if owner != user:
            raise HTTPException(404, "not found")
        return {"id": note_id, "text": text}

    return app


app = create_app()
