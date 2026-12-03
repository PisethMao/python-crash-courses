class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

student1 = Student("Alice", 20)
print(student1.name)
print(student1.age)
student1.display_info()
student1.name = "Bob"
student1.age = 21
print(student1.name)
print(student1.age)