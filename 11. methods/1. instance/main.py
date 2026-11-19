class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

student1 = Student("Alice", 20)
student2 = Student("Bob", 22)
print(student1.greet())
print(student2.greet())