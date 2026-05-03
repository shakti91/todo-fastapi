from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_session
from app.forms.todo_form import TodoForm
from app.schemas.todo_schema import Todo
from app.services.todo_service import todo_service

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("/", response_model=list[Todo])
def get_todos(db: Session = Depends(get_session)):
    return todo_service.list_todos(db)

@router.get("/{todo_id}", response_model=Todo)
def get_todo(todo_id: int, db: Session = Depends(get_session)):
    todo = todo_service.get_todo(db, todo_id)

    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo

@router.post("/", response_model=Todo)
def create_todo(todo_form: TodoForm, db: Session = Depends(get_session)):
    return todo_service.create_todo(db, todo_form.description)

@router.put("/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo_form: TodoForm, db: Session = Depends(get_session)):
    todo = todo_service.update_todo(db, todo_id, todo_form.description, todo_form.completed)

    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo

@router.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_session)):
    deleted = todo_service.delete(db, todo_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Todo not found")

    return None