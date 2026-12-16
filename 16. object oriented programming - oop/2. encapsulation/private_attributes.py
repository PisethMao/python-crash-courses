class Employee:
    def __init__(self):
        self.__salary = 1000
    def get_salary(self):
        return self.__salary

emp = Employee()
print(emp.get_salary())