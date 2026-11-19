def add(a, b):
    return a + b
a = 5
b = 10
result = add(a, b)
print(f"The sum of {a} and {b} is {result}.")

def add(a: int, b: int) -> int:
    return a + b
a = 5
b = 10
result = add(a, b)
print(f"The sum of {a} and {b} is {result}.")