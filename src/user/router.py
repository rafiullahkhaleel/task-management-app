from fastapi import APIRouter, Depends,status,Request
from sqlalchemy.orm import Session
from src.user import controller
from src.user.dtos import UserSchema,UserResponseSchema
from src.utils.db import get_db
from src.user.dtos import UserLoginSchema

user_routes = APIRouter(prefix="/user")

@user_routes.post("/register",status_code=status.HTTP_201_CREATED)
def register_user(body:UserSchema,db:Session = Depends(get_db)):
    return controller.register_user(body,db)

@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login_user(body:UserLoginSchema,db:Session = Depends(get_db)):
    return controller.login_user(body,db)

@user_routes.get("/is_auth",status_code=status.HTTP_200_OK,response_model=UserResponseSchema)
def is_authenticated(request:Request,db:Session = Depends(get_db)):
    return controller.is_authenticated(request,db)