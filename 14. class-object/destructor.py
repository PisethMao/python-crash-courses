class Student:
    def __init__(self, name):
        self.name = name
        print(f"Student {self.name} has been created.")

    def __del__(self):
        print(f"Student {self.name} has been deleted.")

student = Student("Alice")
del student