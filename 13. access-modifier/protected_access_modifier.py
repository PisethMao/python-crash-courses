class Person:
    def __init__(self, name):
        self._name = name
    def _display_name(self):
        print(f"Name: {self._name}")
class Student(Person):
    def __init__(self, name, university):
        super().__init__(name)
        self.university = university
    def display_info(self):
        print(f"Name: {self._name}, University: {self.university}")
        self._display_name()

student1 = Student("Alice", "XYZ University")
student1.display_info()
print(student1._name)