from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from typing import List

app = FastAPI()

DATABASE_URL = "sqlite:///tasks.db"

# Define the Task model
class Task(BaseModel):
    id: int = None
    title: str
    description: str

# Initialize the database connection
def get_db():
    db = sqlite3.connect(DATABASE_URL)
    db.row_factory = sqlite3.Row
    return db

# Create a table if it doesn't exist
def create_table():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT
        )
    """)
    db.commit()
    db.close()

create_table()


# GET all tasks
@app.get("/tasks", response_model=List[Task])
async def read_tasks():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    db.close()
    return [Task(**row) for row in tasks]


# GET a specific task by ID
@app.get("/tasks/{task_id}", response_model=Task)
async def read_task(task_id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    db.close()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return Task(**task)


# POST a new task
@app.post("/tasks", response_model=Task)
async def create_task(task: Task):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", (task.title, task.description))
    db.commit()
    task.id = cursor.lastrowid
    db.close()
    return task


# PUT (update) a task
@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, task: Task):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE tasks SET title = ?, description = ? WHERE id = ?", (task.title, task.description, task_id))
    db.commit()
    db.close()
    return Task(**get_task_by_id(task_id))


# DELETE a task
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    db.close()
    return {"message": "Task deleted"}

def get_task_by_id(task_id: int):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    db.close()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return Task(**task)