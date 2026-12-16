class Calculator:
    def add(self, a, b, c=0):
        return a + b + c

calculator = Calculator()
print(calculator.add(5, 10))
print(calculator.add(5, 10, 15))