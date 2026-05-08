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
    return new_task


def get_task(db:Session):
    tasks = db.query(TaskModel).all()
    return tasks

def get_one_task(task_id:int,db:Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

def update_task(body:TaskSchema,task_id:int,db:Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    data = body.model_dump()
    task.title = data["title"]
    task.description = data["description"]
    task.is_completed = data["is_completed"]
    db.commit()
    db.refresh(task)
    return task

def delete_task(task_id:int,db:Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return None