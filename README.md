# Task Management App

A small FastAPI-based task management application with user and task modules, SQLAlchemy database setup, and environment-based configuration.

## Project Structure

- `main.py` - application entrypoint and FastAPI app initialization
- `src/task/` - task-related models, DTOs, controllers, and router
- `src/user/` - user-related models, DTOs, controllers, and router
- `src/utils/` - shared utilities including database connection and app settings
- `.env` - environment variables used for configuration

## Features

- FastAPI application
- SQLAlchemy ORM database support
- Database connection configured from `.env`
- Separate user and task modules for clean structure

## Requirements

The project requires Python and these packages:

- `fastapi`
- `uvicorn`
- `sqlalchemy`
- `pydantic-settings`

> Note: `requirement.txt` is currently empty, so you may need to install dependencies manually.

## Installation

1. Create and activate a Python virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install required packages:

```powershell
pip install fastapi uvicorn sqlalchemy pydantic-settings
```

3. Create a `.env` file at the project root with your database connection string:

```env
DB_CONNECTION=sqlite:///./app.db
```

## Run the app

Start the server using Uvicorn:

```powershell
uvicorn main:app --reload
```

Then open the interactive API docs at:

- http://127.0.0.1:8000/docs

## Notes

- The database tables are created automatically on startup using `Base.metadata.create_all(engine)` in `main.py`.
- If you add additional routes or models, make sure to register routers and include them in `main.py`.
