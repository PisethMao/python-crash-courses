class Animal:
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
class Cat(Animal):
    def sound(self):
        print("Cat meows")
class Bird(Animal):
    def sound(self):
        print("Bird chirps")

animals = [Dog(), Cat(), Bird()]
for animal in animals:
    animal.sound()