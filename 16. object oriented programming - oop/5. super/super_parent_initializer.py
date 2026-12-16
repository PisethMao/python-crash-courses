class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
    def display_info(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Programming Language: {self.programming_language}")

dev = Developer("Alice", 80000, "Python")
dev.display_info()