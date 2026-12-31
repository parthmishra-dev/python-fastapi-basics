from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_create_and_get_task():
    created = client.post("/tasks", json={"title": "Revise DBMS"})
    assert created.status_code == 201
    task_id = created.json()["id"]
    assert client.get(f"/tasks/{task_id}").json()["title"] == "Revise DBMS"


def test_missing_task_is_404():
    assert client.get("/tasks/999999").status_code == 404


def test_validation_rejects_empty_title():
    assert client.post("/tasks", json={"title": ""}).status_code == 422
