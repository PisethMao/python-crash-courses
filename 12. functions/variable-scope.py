# 1. Local Variables
def calculate_area():
    result = 100
    print(f"The area is {result}.")
calculate_area()

# 2. Global Variables
tax_rate = 0.05
def calculate_tax(amount):
    tax = amount * tax_rate
    print(f"The tax on {amount} is {tax}.")
calculate_tax(1000)