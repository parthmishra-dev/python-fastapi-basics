"""FastAPI basics: a small typed CRUD API for study tasks.

Run:  uvicorn main:app --reload
Docs: http://127.0.0.1:8000/docs

Storage is an in-memory dict on purpose (learning project); data resets on restart.
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="Study Tasks API", version="0.1.0")


class TaskIn(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    done: bool = False


class Task(TaskIn):
    id: int


_tasks: dict[int, Task] = {}
_next_id = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/tasks", response_model=list[Task])
def list_tasks(done: bool | None = Query(default=None)) -> list[Task]:
    tasks = list(_tasks.values())
    if done is not None:
        tasks = [t for t in tasks if t.done is done]
    return tasks


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(payload: TaskIn) -> Task:
    global _next_id
    task = Task(id=_next_id, **payload.model_dump())
    _tasks[task.id] = task
    _next_id += 1
    return task


def _get(task_id: int) -> Task:
    task = _tasks.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    return _get(task_id)


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskIn) -> Task:
    _get(task_id)
    task = Task(id=task_id, **payload.model_dump())
    _tasks[task_id] = task
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    _get(task_id)
    del _tasks[task_id]
