from src.utils.db import Base,engine
from fastapi import FastAPI
from src.task.router import task_router
from src.user.router import user_routes

Base.metadata.create_all(engine)

app = FastAPI(title="My")
app.include_router(task_router)
app.include_router(user_routes)