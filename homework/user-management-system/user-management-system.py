import requests
import csv

url = "https://jsonplaceholder.typicode.com/users"
users = []
try:
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        users = response.json()
        print("Users fetched successfully!")
    else:
        print("Failed to fetch users!")
except requests.exceptions.RequestException as e:
    print(f"Error fetching users: {e}")
while True:
    print("\n===== USER MANAGEMENT SYSTEM =====")
    print("1. Display All Users")
    print("2. Search User")
    print("3. Count Total Users")
    print("4. Export Users to CSV")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\n===== ALL USERS =====")
        for user in users:
            print(f"Name: {user['name']}")
            print(f"Username: {user['username']}")
            print(f"Email: {user['email']}")
            print(f"City: {user['address']['city']}")
            print("-" * 40)
    elif choice == "2":
        username = input("Enter username to search: ")
        found = False
        for user in users:
            if username.lower() == user["username"].lower():
                print("\nUser Found!")
                print(f"Name: {user['name']}")
                print(f"Email: {user['email']}")
                print(f"Phone: {user['phone']}")
                print(f"City: {user['address']['city']}")
                found = True
                break
        if not found:
            print("User not found!")
    elif choice == "3":
        total_users = len(users)
        print(f"\nTotal Users: {total_users}")
    elif choice == "4":
        fieldnames = ["id", "name", "username", "email", "phone", "website"]
        with open("users.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for user in users:
                writer.writerow({
                    "id": user["id"],
                    "name": user["name"],
                    "username": user["username"],
                    "email": user["email"],
                    "phone": user["phone"],
                    "website": user["website"]
                })
        print("\nUsers exported to users.csv successfully!")
    elif choice == "5":
        print("\nThank you for using User Management System!")
        break
    else:
        print("Invalid choice! Please try again.")