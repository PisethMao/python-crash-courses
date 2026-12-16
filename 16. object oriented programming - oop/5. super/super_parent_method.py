class Employee:
    def work(self):
        print("Employee is working.")
class Developer(Employee):
    def work(self):
        super().work()
        print("Developer is coding.")

dev = Developer()
dev.work()