from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version_reports_the_commit(monkeypatch):
    monkeypatch.setenv("GIT_COMMIT", "abc123")
    assert client.get("/version").json() == {"commit": "abc123"}


def test_api_docs_are_not_exposed():
    assert client.get("/docs").status_code == 404
