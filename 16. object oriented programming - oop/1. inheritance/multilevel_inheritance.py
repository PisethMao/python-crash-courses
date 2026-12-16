class Person:
    def eat(self):
        print("Person is eating.")
class Employee(Person):
    def work(self):
        print("Employee is working.")
class Developer(Employee):
    def code(self):
        print("Developer is coding.")

dev = Developer()
dev.eat()
dev.work()
dev.code()