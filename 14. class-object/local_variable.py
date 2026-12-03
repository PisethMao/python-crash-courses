class Employee:
    company_name = "Tech Solutions"
    def __init__(self, salary):
        self.salary = salary
    def calculate_salary(self):
        bonus = 100
        return self.salary + bonus

employee1 = Employee(5000)
print(f"Company: {Employee.company_name}")
print(f"Employee Salary: {employee1.calculate_salary()}")