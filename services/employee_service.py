from db.models import Employee
from sqlalchemy.orm import Session
from services.employee_service_exception import EmployeeNotFound

class EmployeeService:
    SUFFIX_LENGTH = 6
    session: Session
    
    def __init__(self, session: Session):
        self.employees = {}
        self.session = session

    def add_employee(self, name, email, position):
        index = self.session.query(Employee).count() + 1
        idSuffixLen = self.SUFFIX_LENGTH - len(str(index))
        employeeId = 'E-' + '0'*idSuffixLen + str(index)
        newEmployee = Employee (
            id=employeeId,
            name=name,
            email=email,
            position=position
            )
        self.session.add(newEmployee)
        self.session.commit()
        self.session.refresh(newEmployee)
        return newEmployee
    
    def get_employee(self, emp_id):
        employee = self.session.get(Employee, emp_id)
        self.session.refresh(employee)
        return employee            

    def update_employee(self, emp_id, name=None, email=None, position=None):
        employee = self.session.get(Employee, emp_id)
        if not employee:
            raise EmployeeNotFound("Employee ID does not exist.")
        if name:
            employee.name = name
        if email:
            employee.email = email
        if position:
            employee.position = position
        self.session.commit()
        self.session.refresh(employee)
        return employee

    def delete_employee(self, emp_id, new_manager_id=None):
        if not emp_id:
            raise ValueError("Employee ID must be provided.")
        
        employee = self.session.get(Employee, emp_id)
        if not employee:
            raise EmployeeNotFound("Employee ID does not exist.")
        # Handle reassignment of manager if needed
        if new_manager_id:
            self.session.query(Employee)\
            .filter(Employee.manager_id == emp_id)\
            .update({Employee.manager_id: new_manager_id})
        self.session.delete(employee)
        self.session.commit()
    
    def list_employees(self):
        employees = self.session.query(Employee).all()
        return employees

    def assign_manager(self, emp_id, manager_id):
        employee = self.session.get(Employee, emp_id)
        manager = self.session.get(Employee, manager_id)
        if not employee or not manager:
            raise EmployeeNotFound("Employee ID or Manager ID does not exist.")
        employee.manager_id = manager_id
        self.session.commit()
        self.session.refresh(employee)
        return employee
    
    def remove_manager(self, emp_id):
        employee = self.session.get(Employee, emp_id)
        if not employee:
            raise EmployeeNotFound("Employee ID does not exist.")
        employee.manager_id = None
        self.session.commit()
        self.session.refresh(employee)
        return employee
    
    def get_manager(self, emp_id):
        employee = self.session.get(Employee, emp_id)
        if not employee:
            raise EmployeeNotFound("Employee ID does not exist.")
        if not employee.manager_id:
            return None
        manager = self.session.get(Employee, employee.manager_id)
        return manager
