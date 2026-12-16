class Student:
    def __init__(self, score):
        self.set_score(score)
    def get_score(self):
        return self.__score
    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
        else:
            raise ValueError("Score must be between 0 and 100")

student = Student(85)
print(student.get_score())
student.set_score(95)
print(student.get_score())