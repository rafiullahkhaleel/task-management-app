from src.task.dtos import TaskSchema
from src.task.models import TaskModel
from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.user.models import UserModel

def create_task(body: TaskSchema,db:Session,user :UserModel):
    data = body.model_dump()
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"],
        user_id=user.id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_task(db:Session):
    tasks = db.query(TaskModel).all()
    return tasks

def get_specific_user_tasks(db:Session,user:UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    return tasks

def get_one_task(task_id:int,db:Session):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

def update_task(body:TaskSchema,task_id:int,db:Session,user:UserModel):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != user.id:
        raise HTTPException(status_code=404, detail="You are not allowed to update this task")
    data = body.model_dump()
    task.title = data["title"]
    task.description = data["description"]
    task.is_completed = data["is_completed"]
    db.commit()
    db.refresh(task)
    return task

def delete_task(task_id:int,db:Session,user:UserModel):
    task = db.query(TaskModel).get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != user.id:
        raise HTTPException(status_code=404, detail="You are not allowed to delete this task")
    db.delete(task)
    db.commit()
    return None