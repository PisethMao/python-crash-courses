def calculate(a: int, b: int, c: int):
    addition = a + b + c
    subtraction = a - b - c
    multiplication = a * b * c
    division = a / b / c if b != 0 and c != 0 else None
    return addition, subtraction, multiplication, division
add_result, sub_result, mul_result, div_result = calculate(10, 5, 2)
print(f"Addition: {add_result}")
print(f"Subtraction: {sub_result}")
print(f"Multiplication: {mul_result}")
if div_result is not None:
    print(f"Division: {div_result}")