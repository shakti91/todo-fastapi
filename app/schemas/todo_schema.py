from pydantic import BaseModel, ConfigDict

class Todo(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    description: str
    completed: bool = False