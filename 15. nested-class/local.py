class Calculator:
    def calculate(self, a, b):
        class Operation:
            def add(self):
                return a + b
            def subtract(self):
                return a - b
        operation = Operation()
        print(f"Addition: {operation.add()}")
        print(f"Subtraction: {operation.subtract()}")

calc = Calculator()
calc.calculate(10, 5)