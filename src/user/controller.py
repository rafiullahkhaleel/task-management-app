from src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException,status
from pwdlib import PasswordHash
from src.user.dtos import UserLoginSchema
import jwt
from src.utils.settings import settings
from datetime import datetime, timedelta

#datetime means current time and timedelta means the minutes that we add to the current time 
# to get the expiration time of the token

password_hasher = PasswordHash.recommended()

def get_hash_password(password):
    return password_hasher.hash(password)


def register_user(body:UserSchema,db:Session):
    is_user_exist = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user_exist:
        raise HTTPException(status_code=400,detail="User already exist")
    is_email_exist = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email_exist:
        raise HTTPException(status_code=400,detail="Email already exist")
    
    hash_password = get_hash_password(body.password)

    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login_user(body:UserLoginSchema,db:Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid username or password")
    
    is_valid_password = password_hasher.verify(body.password,user.hash_password)
    if not is_valid_password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid username or password")
    
    exp_time = datetime.now() + timedelta(minutes=30)
    token_data = {"user_id": user.id,"exp": exp_time} 
    token = jwt.encode(token_data,settings.SECRET_KEY,settings.ALGORITHM)
    
    return {"access_token": token,}