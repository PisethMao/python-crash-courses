class Student:
    def __init__(self, name = "Unknown", age = 0):
        self.name = name
        self.age = age

student1 = Student()
student2 = Student("Alice")
student3 = Student("Bob", 20)
print("Student 1 Name:", student1.name)
print("Student 1 Age:", student1.age)
print("Student 2 Name:", student2.name)
print("Student 2 Age:", student2.age)
print("Student 3 Name:", student3.name)
print("Student 3 Age:", student3.age)