from fastapi import FastAPI
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from db.database import create_and_init_db
from schemas import EmployeeCreate, EmployeeAssignManager
from services import EmployeeServiceDep, EmployeeNotFound

async def lifespan(app: FastAPI):
    create_and_init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.exception_handler(EmployeeNotFound)
async def employee_not_found_exception_handler(request, exc: EmployeeNotFound):
    return JSONResponse(status_code=404, content={"detail": str(exc)})

@app.exception_handler(ValueError)
async def value_error_exception_handler(request, exc: ValueError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})

@app.get("/")
def read_root():
    return {"HRMS": "Welcome to the HRMS API" }

@app.get("/employees")
async def list_employees(employeeService: EmployeeServiceDep):
    return employeeService.list_employees()

@app.get("/employees/{emp_id}")
async def get_employee(emp_id: str, employeeService: EmployeeServiceDep):
    return employeeService.get_employee(emp_id)

@app.post("/employees")
async def create_employee(employee: EmployeeCreate, employeeService: EmployeeServiceDep):
    return employeeService.add_employee(employee.name, employee.email, employee.position)

@app.delete("/employees/{emp_id}")
async def delete_employee(emp_id: str, employeeService: EmployeeServiceDep, new_manager_id: str = None):
    employeeService.delete_employee(emp_id, new_manager_id)
    return {"message": "Employee deleted successfully"}

@app.put("/employees/{emp_id}/manager")
async def assign_manager(emp_id: str, manager_data: EmployeeAssignManager, employeeService: EmployeeServiceDep):
    return employeeService.assign_manager(emp_id, manager_data.manager_id)

@app.get("/employees/{emp_id}/manager")
async def get_manager(emp_id: str, employeeService: EmployeeServiceDep):
    return employeeService.get_manager(emp_id)