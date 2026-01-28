from pydantic import BaseModel

class EmployeeAssignManager(BaseModel):
    manager_id: str