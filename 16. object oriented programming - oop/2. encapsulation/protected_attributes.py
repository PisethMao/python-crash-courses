class Employee:
    def __init__(self):
        self._salary = 1000
class Developer(Employee):
    def display_salary(self):
        print(f"Salary: {self._salary}")

dev = Developer()
dev.display_salary()