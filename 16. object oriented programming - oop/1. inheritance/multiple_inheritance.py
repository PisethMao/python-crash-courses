class Programmer:
    def coding(self):
        print("I can code in Python.")
class Designer:
    def designing(self):
        print("I can design user interfaces.")
class FullStackDeveloper(Programmer, Designer):
    pass

dev = FullStackDeveloper()
dev.coding()
dev.designing()