# FastAPI Task Manager API

A backend API for managing personal tasks using FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication.

## Features

- User registration
- User login
- JWT authentication
- Protected profile route
- Create tasks
- Get current user's tasks
- Get one task by ID
- Update task
- Delete task
- Filter tasks by completed status
- Pagination
- PostgreSQL database
- Clean project structure

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT
- Uvicorn
- Git
- GitHub

## Project Structure

```text
fastapi-task-manager/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── routes/
│   ├── auth_routes.py
│   └── task_routes.py
├── requirements.txt
├── README.md
└── .gitignore