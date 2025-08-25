from pydantic import BaseModel

class TaskBase(BaseModel):
    title: str
    completed: bool = False

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: int

    class Config:
        orm_mode = True



# Pydantic models for task schema:
# TaskBase - shared fields
# TaskCreate - for creating tasks (input)
# Task - for reading tasks (output) with ID
# orm_mode enables ORM to Pydantic conversion
