class MathUtil:
    @staticmethod
    def add(x, y):
        return x + y

    @staticmethod
    def subtract(x, y):
        return x - y

    @staticmethod
    def multiply(x, y):
        return x * y

    @staticmethod
    def divide(x, y):
        if y == 0:
            raise ValueError("Cannot divide by zero.")
        return x / y

    @staticmethod
    def is_even(n):
        return n % 2 == 0

print("Addition:", MathUtil.add(10, 5))
print("Subtraction:", MathUtil.subtract(10, 5))
print("Multiplication:", MathUtil.multiply(10, 5))
try:
    print("Division:", MathUtil.divide(10, 0))
except ValueError as e:
    print(e)
print("Is 10 even?", MathUtil.is_even(10))