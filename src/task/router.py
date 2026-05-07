from fastapi import APIRouter, Depends
from src.task import controller
from src.task.dtos import TaskSchema
from src.utils.db import get_db
task_router = APIRouter(prefix="/tasks")

@task_router.post("/create")
def create_task(body:TaskSchema,db = Depends(get_db)):
    return controller.create_task(body,db)



@task_router.get("/get")
def get_task(db = Depends(get_db)):
    return controller.get_task(db)

@task_router.get("/one_task/{task_id}")
def one_task(task_id:int,db = Depends(get_db)):
    return controller.get_one_task(task_id,db)