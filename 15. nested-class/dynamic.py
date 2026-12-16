Student = type(
'Student', (), {'name': 'John', 'display': lambda self: print(self.name)}
)

student = Student()
student.display()