from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base


class TodoModel(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, nullable=False)
    completed = Column(Boolean, default=False, nullable=False)