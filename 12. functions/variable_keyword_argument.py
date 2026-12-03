def student_info(**kwargs):
    print(kwargs)
    print(f"Name: {kwargs.get('name')}")
    print(f"Age: {kwargs.get('age')}")
    print(f"Major: {kwargs.get('major')}")
student_info(name="Alice", age=20, major="Computer Science")

def show_data(name, *scores, **details):
    print(f"Name: {name}")
    print(f"Scores: {scores}")
    print(f"Details: {details}")
show_data("Bob", 85, 90, 78, age=21, major="Mathematics")