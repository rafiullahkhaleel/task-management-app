from pydantic import BaseModel

class UserSchema(BaseModel):
    name: str
    username: str
    password: str
    email: str

class UserLoginSchema(BaseModel):
    username: str
    password: str
