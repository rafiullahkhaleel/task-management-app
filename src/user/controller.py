from src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException
from pwdlib import PasswordHash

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