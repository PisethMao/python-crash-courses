class Animal:
    def sound(self):
        return "Some generic animal sound"
class Dog(Animal):
    def sound(self):
        return "Bark"
class Cat(Animal):
    def sound(self):
        return "Meow"

animal = Animal()
dog = Dog()
cat = Cat()

animal_sound = animal.sound()
dog_sound = dog.sound()
cat_sound = cat.sound()

print(f"Animal sound: {animal_sound}")
print(f"Dog sound: {dog_sound}")
print(f"Cat sound: {cat_sound}")