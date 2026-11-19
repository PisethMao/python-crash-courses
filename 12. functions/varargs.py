def calculate_sum(*numbers):
    total = 0
    for number in numbers:
        total += number
    return total
print(calculate_sum(1, 2, 3))
print(calculate_sum(4, 5, 6, 7, 8))
print(calculate_sum(10, 20))