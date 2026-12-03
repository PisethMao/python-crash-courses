class Student:
    def __init__(self, id, name, age):
        self.id = id
        self.name = name
        self.age = age
    def student_info(self):
        print(f"Student ID is = {self.id}")
        print(f"Student Name is = {self.name}")
        print(f"Student Age is = {self.age}")

student1 = Student(101, "John", 20)
student2 = Student(102, "Alice", 22)
student1.student_info()
student2.student_info()
