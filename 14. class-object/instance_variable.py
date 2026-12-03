class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

employee1 = Employee("John", 50000)
employee2 = Employee("Jane", 60000)
employee1.salary = 600
print("Employee 1 Name:", employee1.name)
print("Employee 1 Salary:", employee1.salary)
print("Employee 2 Name:", employee2.name)
print("Employee 2 Salary:", employee2.salary)