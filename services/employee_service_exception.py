class EmployeeError(Exception):
  pass

class EmployeeNotFound(EmployeeError):
  pass

class ManagerNotFound(EmployeeError):
  pass

