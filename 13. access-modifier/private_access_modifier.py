class Student:
    def __init__(self, name, score):
        self.name = name
        self.__score = score
    def __display_score(self):
        print(f"Score: {self.__score}")
    def display_info(self):
        print(f"Name: {self.name}")
        self.__display_score()

student1 = Student("Alice", 95)
student1.display_info()

# print(student1.__score)
# student1.__display_score()