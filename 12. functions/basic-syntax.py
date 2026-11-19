def calculate_total(price: float, quantity: int) -> float:
    total = price * quantity
    return total

result = calculate_total(10.5, 3)
print(f"The total cost is: ${result:.2f}")