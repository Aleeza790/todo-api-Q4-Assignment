from fastapi import FastAPI, HTTPException
from models import TodoItem
from database import todos

app = FastAPI(title="Todo List API")

# Create a new todo
@app.post("/todos/", response_model=TodoItem)
def create_todo(todo: TodoItem):
    todos.append(todo)
    return todo

# Get all todos
@app.get("/todos/", response_model=list[TodoItem])
def get_todos():
    return todos

# Get a single todo by id
@app.get("/todos/{todo_id}", response_model=TodoItem)
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

# Update a todo
@app.put("/todos/{todo_id}", response_model=TodoItem)
def update_todo(todo_id: int, updated_todo: TodoItem):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")

# Delete a todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")