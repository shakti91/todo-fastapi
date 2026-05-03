from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.todo import TodoModel
from app.schemas.todo_schema import Todo
from app.repositories.todo_repository import todo_repository

class TodoService:

    def list_todos(self, db: Session) -> list[Todo]:
        todo_models = todo_repository.get_all(db)
        return [Todo.model_validate(todo_model) for todo_model in todo_models]
    
    def get_todo(self, db: Session, todo_id: int):
        todo_model = todo_repository.get_by_id(db, todo_id)
        return Todo.model_validate(todo_model) if todo_model else None

    def create_todo(self, db: Session, description: str):
        todo_model = todo_repository.create(db, description)
        return Todo.model_validate(todo_model)    

    def update_todo(self, db: Session, todo_id: int, description: str, completed: bool):
        todo_model = todo_repository.update(db, todo_id, description, completed)
        return Todo.model_validate(todo_model) if todo_model else None

    def delete_todo(self, db: Session, todo_id: int) -> bool:
        return todo_repository.delete(db, todo_id)

todo_service = TodoService()

