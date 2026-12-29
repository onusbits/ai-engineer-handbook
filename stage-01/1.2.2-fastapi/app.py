# Topic: 1.2.2 FastAPI
# Setup once: uv add fastapi "uvicorn[standard]"
# Run: uv run uvicorn app:app --reload --app-dir stage-01/1.2.2-fastapi
# Then open: http://127.0.0.1:8000/docs  (free test page, made by FastAPI)
# Use case: todo API, same as lesson 1.2.1 but in 25 lines
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Todo API")

todos = [{"id": 1, "title": "Learn FastAPI", "done": False}]


@app.get("/todos")
def list_todos(done: bool | None = None):  # ?done=true is a query parameter
    if done is None:
        return todos
    return [t for t in todos if t["done"] == done]


@app.get("/todos/{todo_id}")  # {todo_id} is a path parameter
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.post("/todos", status_code=201)
def create_todo(title: str):
    todo = {"id": len(todos) + 1, "title": title, "done": False}
    todos.append(todo)
    return todo
