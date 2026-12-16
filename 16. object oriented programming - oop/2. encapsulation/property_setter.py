class Student:
    def __init__(self, score):
        self.score = score
    @property
    def score(self):
        return self.__score
    @score.setter
    def score(self, value):
        if 0 <= value <= 100:
            self.__score = value
        else:
            raise ValueError('score must be between 0 and 100')

s = Student(60)
s.score = 99
print(s.score)