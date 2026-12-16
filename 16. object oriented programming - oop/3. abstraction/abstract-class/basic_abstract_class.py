from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

dog = Dog()
cat = Cat()
dog_sound = dog.make_sound()
cat_sound = cat.make_sound()
print(f"Dog sound: {dog_sound}")
print(f"Cat sound: {cat_sound}")