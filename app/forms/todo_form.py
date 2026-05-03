from pydantic import BaseModel


class TodoForm(BaseModel):
    description: str
    completed: bool = False