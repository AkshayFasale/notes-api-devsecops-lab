from app.main import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health():
    resp = client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "okay"}


def test_list_notes():
    resp = client().get("/api/notes")
    assert resp.status_code == 200
    assert isinstance(resp.get_json(), list)


def test_add_note_requires_text():
    resp = client().post("/api/notes", json={})
    assert resp.status_code == 400


def test_add_note():
    resp = client().post("/api/notes", json={"text": "hello"})
    assert resp.status_code == 201
    assert resp.get_json()["text"] == "hello"
