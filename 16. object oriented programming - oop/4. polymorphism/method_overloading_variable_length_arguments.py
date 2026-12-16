class Calculator:
    def add(self, *numbers):
        return sum(numbers)

calculator = Calculator()
result1 = calculator.add(1, 2)
result2 = calculator.add(1, 2, 3, 4, 5)
result3 = calculator.add(10, 20, 30)
print("Result 1:", result1)
print("Result 2:", result2)
print("Result 3:", result3)