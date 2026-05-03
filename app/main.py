from fastapi import FastAPI
from app.api.todos_router import router as todos_router
from app.db.migrations import run_migrations

run_migrations()

app = FastAPI()

app.include_router(todos_router)