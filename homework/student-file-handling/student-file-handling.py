name = input("Enter your name: ")
age = input("Enter your age: ")
course = input("Enter your course: ")
with open("student.txt", "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Course: {course}\n")
print("\nStudent information saved successfully!")
with open("student.txt", "r") as file:
    content = file.read()
print("\n===== Student Information =====")
print(content)
language = input("Enter your favorite programming language: ")
with open("student.txt", "a") as file:
    file.write(f"Favorite Language: {language}\n")
print("\nNew information added successfully!")
with open("student.txt", "r") as file:
    content = file.read()
print("\n===== Edit Student Information =====")
print(content)
print("1. Name")
print("2. Age")
print("3. Course")
print("4. Favorite Language")
choice = input("Choose information to update (1-4): ")
if choice == "1":
    new_name = input("Enter new name: ")
    content = content.replace(f"Name: {name}\n", f"Name: {new_name}\n")
elif choice == "2":
    new_age = input("Enter new age: ")
    content = content.replace(f"Age: {age}\n", f"Age: {new_age}\n")
elif choice == "3":
    new_course = input("Enter new course: ")
    content = content.replace(f"Course: {course}\n", f"Course: {new_course}\n")
elif choice == "4":
    new_language = input("Enter new favorite language: ")
    content = content.replace(f"Favorite Language: {language}\n", f"Favorite Language: {new_language}\n")
else:
    print("Invalid choice!")
if choice in ("1", "2", "3", "4"):
    with open("student.txt", "w") as file:
        file.write(content)
    print("\nInformation updated successfully!")
with open("student.txt", "r") as file:
    updated_content = file.read()
print("\n===== Final Student Information =====")
print(updated_content)