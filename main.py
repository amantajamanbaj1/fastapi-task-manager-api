from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from routes.auth_routes import router as auth_router
from routes.task_routes import router as task_router

from database import engine, get_db
from models import Base, User, Task

from schemas import UserCreate, UserResponse, UserLogin, TaskCreate, TaskUpdate, TaskResponse, TaskListResponse
from auth import create_access_token, get_current_user
app = FastAPI()
app.include_router(auth_router)
app.include_router(task_router)

Base.metadata.create_all(bind=engine)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@app.get("/")
def home():
    return {"message": "FastAPI Task Manager API working"}
