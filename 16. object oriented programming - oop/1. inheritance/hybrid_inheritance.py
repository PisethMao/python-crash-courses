class Person:
    def eat(self):
        print("Person is eating.")
class Programmer(Person):
    def coding(self):
        print("Programmer is coding.")
class Designer(Person):
    def designing(self):
        print("Designer is designing.")
class FullStackDeveloper(Programmer, Designer):
    pass

dev = FullStackDeveloper()
dev.eat()
dev.coding()
dev.designing()