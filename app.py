from enum import Enum
from uuid import uuid4
from typing import Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="Task Service")


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class CreateTaskRequest(BaseModel):
    agent_id: str
    description: str


class UpdateStatusRequest(BaseModel):
    status: TaskStatus


class Task(BaseModel):
    id: str
    agent_id: str
    description: str
    status: TaskStatus

tasks: Dict[str, Task] = {}


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(request: CreateTaskRequest):
    task_id = str(uuid4())

    task = Task(
        id=task_id,
        agent_id=request.agent_id,
        description=request.description,
        status=TaskStatus.PENDING
    )

    tasks[task_id] = task

    return task


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: str):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]


@app.patch("/tasks/{task_id}/status",
           response_model=Task)
def update_task_status(
        task_id: str,
        request: UpdateStatusRequest):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task = tasks[task_id]

    task.status = request.status

    tasks[task_id] = task

    return task


@app.get("/agents/{agent_id}/tasks",
         response_model=List[Task])
def list_tasks(agent_id: str):

    result = [
        task
        for task in tasks.values()
        if task.agent_id == agent_id
    ]

    return result