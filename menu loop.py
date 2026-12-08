import datetime

while True:
    print("\n===== MENU =====")
    print("1. Say hello")
    print("2. Show the date")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Hello! Welcome to Python.")

    elif choice == "2":
        today = datetime.date.today()
        print("Today's date:", today)

    elif choice == "3":
        print("Thank you! Goodbye.")
        break

    else:
        print("Invalid choice! Please try again.")
