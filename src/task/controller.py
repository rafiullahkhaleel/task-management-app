from src.task.dtos import TaskSchema
from src.task.models import TaskModel
from sqlalchemy.orm import Session
from fastapi import HTTPException

def create_task(body: TaskSchema,db:Session):
    data = body.model_dump()
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"]
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"message": "Task created successfully...", "data": new_task}

def get_task(db:Session):
    tasks = db.query(TaskModel).all()
    return {"message": "Tasks retrieved successfully...", "data": tasks}

def get_one_task(task_id:int,db:Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task retrieved successfully...", "data": task}