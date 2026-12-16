class Employee:
    def work(self):
        print("Employee is working.")
class Developer(Employee):
    def coding(self):
        print("Developer is coding.")

dev = Developer()
dev.work()
dev.coding()