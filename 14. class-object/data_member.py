class Student:
    name = "John"
    age = 20
    gender = "Male"
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")

student1 = Student()
student1.display_info()