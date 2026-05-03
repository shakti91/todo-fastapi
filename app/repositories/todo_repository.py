from sqlalchemy.orm import Session
from app.models.todo import TodoModel


class TodoRepository:
    def get_all(self, db: Session) -> list[TodoModel]:
        return db.query(TodoModel).order_by(TodoModel.id).all()
    
    def get_by_id(self, db: Session, todo_id: int) -> TodoModel | None:
        return (
            db.query(TodoModel)
            .filter(TodoModel.id == todo_id)
            .first()
        )
    
    def create(self, db: Session, description: str) -> TodoModel:
        todo = TodoModel(description=description)

        db.add(todo)
        db.commit()
        db.refresh(todo)

        return todo
    
    def update(self, db: Session, todo_id: int, description: str | None, completed: bool | None) -> TodoModel | None:
        todo = self.get_by_id(db, todo_id)

        if not todo:
            return None

        if description is not None:
            todo.description = description

        if completed is not None:
            todo.completed = completed

        db.commit()
        db.refresh(todo)

        return todo

    def delete(self, db: Session, todo_id: int) -> bool:
        todo = self.get_by_id(db, todo_id)

        if not todo:
            return False

        db.delete(todo)
        db.commit()

        return True

todo_repository = TodoRepository()