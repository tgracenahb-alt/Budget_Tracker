def show_menu():
    """Display options and return the cleaned choice."""
    print("\nMAIN MENU")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. List Transactions")
    print("4. Show Summary")
    print("0. Exit")
    return input("Enter your choice: ").strip()


def add_income():
    """Show the Add Income placeholder."""
    print("Add Income selected - Coming soon")


def add_expense():
    """Show the Add Expense placeholder."""
    print("Add Expense selected - Coming soon")


def list_transactions():
    """Show the List Transactions placeholder."""
    print("List Transactions selected - Coming soon")


def show_summary():
    """Show the Show Summary placeholder."""
    print("Show Summary selected - Coming soon")


def main():
    """Run the menu until the user exits."""
    print("=" * 40)
    print("WELCOME TO BUDGET TRACKER")
    print("=" * 40)
    while True:
        choice = show_menu()
        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            list_transactions()
        elif choice == "4":
            show_summary()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a listed number.")


if __name__ == "__main__":
    main()
