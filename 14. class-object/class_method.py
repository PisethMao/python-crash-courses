class Student:
    school_name = "ABC School"
    @classmethod
    def change_school_name(cls, new_name):
        cls.school_name = new_name
    @classmethod
    def get_school_name(cls):
        return cls.school_name

print(Student.get_school_name())
Student.change_school_name("XYZ School")
print(Student.get_school_name())