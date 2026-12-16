class Employee:
    def work(self):
        print("Employee is working.")
class Developer(Employee):
    def coding(self):
        print("Developer is coding.")
class Tester(Employee):
    def testing(self):
        print("Tester is testing.")

dev = Developer()
test = Tester()
dev.work()
dev.coding()
test.work()
test.testing()