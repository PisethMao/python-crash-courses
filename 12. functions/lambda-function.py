square = lambda x: x ** 2
print(square(5))

students = [
    {"name": "Alice", "age": 20},
    {"name": "Bob", "age": 22},
]
students.sort(key=lambda student: student["age"])
print(students)