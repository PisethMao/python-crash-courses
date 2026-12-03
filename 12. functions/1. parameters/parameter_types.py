# 1. Positional Arguements
def greet(name, age):
    print(f"Hello, {name}! You are {age} years old.")
greet("Alice", 30)

# 2. Keyword Arguements
def greet(name, age):
    print(f"Hello, {name}! You are {age} years old.")
greet(age=30, name="Alice")

# 3. Default Parameters
def greet(name, age=25):
    print(f"Hello, {name}! You are {age} years old.")
greet("Alice")

# 4. Keyword-only Parameters
def greet(name, *, age):
    print(f"Hello, {name}! You are {age} years old.")
greet("Alice", age=30)

# 5. Positional-only Parameters
def greet(name, /, age):
    print(f"Hello, {name}! You are {age} years old.")
greet("Alice", 30)