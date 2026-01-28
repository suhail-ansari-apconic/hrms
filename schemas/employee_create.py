from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name: str
    position: str|None = None
    email: str
    manager_id: str | None = None