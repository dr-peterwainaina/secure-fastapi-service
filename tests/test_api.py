from fastapi.testclient import TestClient
from app.main import create_app

client = TestClient(create_app({"t-alice": "alice", "t-bob": "bob"}))
ALICE = {"Authorization": "Bearer t-alice"}
BOB = {"Authorization": "Bearer t-bob"}


def test_requires_token():
    assert client.post("/notes", json={"text": "x"}).status_code == 401


def test_owner_only():
    note_id = client.post("/notes", json={"text": "hi"}, headers=ALICE).json()["id"]
    assert client.get(f"/notes/{note_id}", headers=ALICE).json()["text"] == "hi"
    assert client.get(f"/notes/{note_id}", headers=BOB).status_code == 404


def test_validation():
    assert client.post("/notes", json={"text": ""}, headers=ALICE).status_code == 422
    assert client.post("/notes", json={"text": "a", "admin": True}, headers=ALICE).status_code == 422
