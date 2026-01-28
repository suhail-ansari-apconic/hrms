from services import EmployeeService
from menu import get_choice
from db.base import Base
from db.database import engine

menuOptions = [
    "Add Employee",
    "Get Employee",
    "Get Manager",
    "Update Employee",
    "Assign Manager",
    "Remove Manager",
    "Delete Employee",
    "List Employees",
    "Exit"]
choice = get_choice(menuOptions)
employee_service = EmployeeService()

def init_db():
    Base.metadata.create_all(bind=engine)

def addingNewEmployeeCLI():
    print("Adding a new Employee, Enter Employee Details: ")
    name = input("Name: ")
    email = input("Email: ")
    position = input("Position: ")
    employee_service.add_employee(name, email, position)

def getManagerCLI():
    empId = input("Enter Employee ID: ")
    print("Employee id entered: ", empId)
    try:
        manager = employee_service.get_manager(empId)
        if manager:
            print(f"Manager of Employee ID {empId} is {manager.name} (ID: {manager.id})")
        else:
            print(f"Employee ID {empId} has no manager assigned.")
    except ValueError as e:
        print(e)
  
def viewEmployeeCLI():
    empId = input("Enter Employee ID: ")
    print("Employee id entered: ", empId)
    employee = employee_service.get_employee(empId)
    if employee:
        print(f"ID: {empId}, Name: {employee.name}, Email: {employee.email}, Position: {employee.position}")
    else:
        print("Employee not found.")

def assignManagerCLI():
    empId = input("Enter Employee ID: ")
    managerId = input("Enter Manager ID: ")
    try:
        employee_service.assign_manager(empId, managerId)
        print(f"Manager with ID {managerId} assigned to Employee with ID {empId}.")
    except ValueError as e:
        print(e)

def removeManagerCLI():
    empId = input("Enter Employee ID: ")
    try:
        employee_service.remove_manager(empId)
        print(f"Manager removed from Employee with ID {empId}.")
    except ValueError as e:
        print(e)

def listEmployeesCLI():
    employees = employee_service.list_employees()
    if not employees:
        print("No employees found.")
    else:
        for emp in employees:
            print(f"ID: {emp.id}, Name: {emp.name}, Email: {emp.email}, Position: {emp.position}")

def deleteEmployeeCLI():
    empId = input("Enter Employee ID to delete: ")
    newManagerId = input("Enter New Manager ID for reassignment (or press Enter to skip): ")
    if newManagerId.strip() == "":
        newManagerId = None
    try:
        employee_service.delete_employee(empId, newManagerId)
        print(f"Employee with ID {empId} deleted.")
    except ValueError as e:
        print(e)

def updateEmployeeCLI():
    empId =  input("Enter Employee ID to update: ")
    nameInput = input("Enter new name (or press Enter to skip): ")
    emailInput = input("Enter new email (or press Enter to skip): ")
    positionInput = input("Enter new position (or press Enter to skip): ")

    name = nameInput.strip() or None
    email = emailInput.strip() or None
    position = positionInput.strip() or None

    try:
        employee_service.update_employee(empId, name, email, position)
        print(f"Employee with ID {empId} updated.")
    except ValueError as e:
        print(e)

init_db()
while(choice < len(menuOptions)):
  if (choice == 1):
    print("Adding Employee...");
    addingNewEmployeeCLI()
  elif (choice == 2):
    print("Viewing Employee...")
    viewEmployeeCLI()
  elif (choice == 3):
    print("Getting Manager...")
    getManagerCLI()
  elif (choice == 4):
    print("Updating Employee...");
    updateEmployeeCLI()
  elif (choice == 5):
    print("Assigning Manager...");
    assignManagerCLI()
  elif (choice == 6):
    print("Removing Manager...");
    removeManagerCLI()
  elif (choice == 7):
    print("Deleting Employee...");
    deleteEmployeeCLI()
  elif (choice == 8):
    print("Listing Employees...");
    listEmployeesCLI()
  elif(choice == 9):
    print("Exiting...")
  choice = get_choice(menuOptions)

