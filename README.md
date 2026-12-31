# Python FastAPI Basics

A small learning project: a typed CRUD API for study tasks, built with FastAPI and Pydantic. It demonstrates path/query parameters, request validation, response models, status codes and 404 handling.

> Storage is an in-memory dict on purpose — data resets when the server restarts. This is a learning project, not a production service.

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/health` | Health check |
| GET | `/tasks?done=true` | List tasks, optionally filtered |
| POST | `/tasks` | Create a task (201) |
| GET | `/tasks/{id}` | Get one task (404 if missing) |
| PUT | `/tasks/{id}` | Replace a task |
| DELETE | `/tasks/{id}` | Delete a task (204) |

## Run

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive Swagger UI.

Example:

```bash
curl -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d '{"title": "Revise DBMS"}'
curl http://127.0.0.1:8000/tasks
```

## Tests

```bash
pytest -q
```

`test_main.py` covers health, create/get, 404 and validation (422) using FastAPI's TestClient.

## Author

Parth Mishra — https://github.com/parthmishra-dev
