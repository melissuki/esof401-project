from app import app

def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"

def test_add_note_requires_text():
    client = app.test_client()
    assert client.post("/notes", json={}).status_code == 400