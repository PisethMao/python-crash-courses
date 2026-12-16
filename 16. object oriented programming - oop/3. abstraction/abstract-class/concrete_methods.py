from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name):
        self.name = name

    def display_info(self):
        print(f"Employee Name: {self.name}")

    @abstractmethod
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        return 1000

class PartTimeEmployee(Employee):
    def calculate_salary(self):
        return 500

employee1 = FullTimeEmployee("Alice")
employee2 = PartTimeEmployee("Bob")
employee1.display_info()
print(f"Salary: {employee1.calculate_salary()}")
employee2.display_info()
print(f"Salary: {employee2.calculate_salary()}")