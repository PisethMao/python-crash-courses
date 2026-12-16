class University:
    def __init__(self, name):
        self.name = name

    class Student:
        def __init__(self, university, student_name):
            self.university = university
            self.student_name = student_name
        def display_info(self):
            print(f"Student Name: {self.student_name}, University: {self.university.name}")

university = University("Harvard")
student = University.Student(university, "Alice")
student.display_info()