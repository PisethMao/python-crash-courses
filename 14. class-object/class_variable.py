class Student:
    school_name = "ABC School"
    def __init__(self, name):
        self.name = name

student1 = Student("Alice")
student2 = Student("Bob")
print(student1.name)
print(student2.name)
Student.school_name = "XYZ School"
print(student1.school_name)
print(student2.school_name)