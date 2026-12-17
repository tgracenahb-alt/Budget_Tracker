print("=" * 40)
print("WELCOME TO BUDGET TRACKER")
print("=" * 40)
while True:
    print("\nMAIN MENU")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. List Transactions")
    print("4. Show Summary")
    print("0. Exit")
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        print("Add Income selected - Coming soon")
    elif choice == "2":
        print("Add Expense selected - Coming soon")
    elif choice == "3":
        print("List Transactions selected - Coming soon")
    elif choice == "4":
        print("Show Summary selected - Coming soon")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please choose a listed number.")
