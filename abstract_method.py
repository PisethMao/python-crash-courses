from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self) -> str:
        pass
class Dog(Animal):
    def sound(self) -> str:
        return "Woof!"
dog = Dog()
print(dog.sound())