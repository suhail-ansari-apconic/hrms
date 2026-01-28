from .employee_service import EmployeeService
from typing import Annotated
from fastapi import Depends
from services import EmployeeService
from db.database import SessionDep
from .employee_service_exception import EmployeeError, EmployeeNotFound, ManagerNotFound

def get_employee_service(session: SessionDep) -> EmployeeService:
    return EmployeeService(session)

EmployeeServiceDep = Annotated[EmployeeService, Depends(get_employee_service)]

__all__ = ["EmployeeServiceDep", "EmployeeError", "EmployeeNotFound", "ManagerNotFound"]
