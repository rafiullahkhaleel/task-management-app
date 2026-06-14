from fastapi import APIRouter, Depends,status
from src.task import controller
from src.task.dtos import TaskSchema,TaskResponseSchema
from src.utils.db import get_db
from sqlalchemy.orm import Session
from src.utils.helpers import is_authenticated
from src.user.models import UserModel

task_router = APIRouter(prefix="/tasks")

@task_router.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(
    body:TaskSchema,
    db:Session = Depends(get_db),
      user:UserModel = Depends(is_authenticated)
      ):
    return controller.create_task(body,db,user)



@task_router.get("/get", response_model=list[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_task(db:Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.get_task(db)


@task_router.get("/get_specific",response_model=list[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_specific_user_task(db:Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.get_specific_user_tasks(db,user)

@task_router.get("/one_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def one_task(task_id:int,db:Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.get_one_task(task_id,db)

@task_router.put("/update/{task_id}",response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema,task_id:int,db:Session = Depends(get_db),user:UserModel = Depends(is_authenticated) ):
    return controller.update_task(body,task_id,db,user)



@task_router.delete("/delete/{task_id}",response_model=None,status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,db:Session = Depends(get_db),user:UserModel = Depends(is_authenticated)):
    return controller.delete_task(task_id,db,user)