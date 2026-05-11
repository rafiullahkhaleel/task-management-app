from fastapi import Request,HTTPException,status,Depends
from sqlalchemy.orm import Session
from src.utils.settings import settings
from src.user.models import UserModel
from jwt.exceptions import InvalidTokenError
from src.utils.db import get_db
from datetime import datetime
import jwt



def is_authenticated(request: Request, db: Session = Depends(get_db)):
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