from src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException,status,Request
from pwdlib import PasswordHash
from src.user.dtos import UserLoginSchema
import jwt
from src.utils.settings import settings
from datetime import datetime, timedelta
from jwt import ExpiredSignatureError, InvalidTokenError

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
    
    exp_time = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token_data = {"user_id": user.id,"exp": exp_time} 
    token = jwt.encode(token_data,settings.SECRET_KEY,settings.ALGORITHM)
    
    return {"access_token": token,}



def is_authenticated(request: Request, db: Session):
    try:    
        auth_header = request.headers.get("authorization")

        if not auth_header:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Authorization header missing")
        token = auth_header.split(" ")[-1]

        data = jwt.decode(token, settings.SECRET_KEY,settings.ALGORITHM)
        user_id = data.get("user_id")
        exp_time = int(data.get("exp"))
        current_time = datetime.now().timestamp()

        if current_time > exp_time:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Token expired")
        
        user = db.query(UserModel).filter(UserModel.id == user_id).first()

        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token")

        return user
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token")