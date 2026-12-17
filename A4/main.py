from datetime import date
from decimal import Decimal, InvalidOperation


def read_text(prompt):
    """Keep asking until the field contains text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")


def read_date():
    """Accept a real calendar date in year-month-day order."""
    while True:
        value = read_text("Date (YYYY-MM-DD): ")
        try:
            if date.fromisoformat(value).isoformat() == value:
                return value
        except ValueError:
            pass
        print("Use a valid date such as 2026-12-17.")


def read_amount():
    """Accept positive money amounts up to two decimal places."""
    while True:
        text = input("Amount (Rs): ").strip()
        try:
            amount = Decimal(text)
            if (amount.is_finite() and 0 < amount < 10**15
                    and amount.as_tuple().exponent >= -2):
                return amount
        except InvalidOperation:
            pass
        print("Enter a positive amount below 10^15 with at most two decimal places.")


def show_menu():
    """Display options and return the cleaned choice."""
    print("\nMAIN MENU")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. List Transactions")
    print("4. Show Summary")
    print("0. Exit")
    return input("Enter your choice: ").strip()


def read_details():
    """Collect the four fields shared by both actions."""
    day = read_date()
    amount = read_amount()
    category = read_text("Category: ")
    description = read_text("Description: ")
    return day, amount, category, description


def add_income(transactions):
    """Record one income entry."""
    day, amount, category, description = read_details()
    transactions.append({
        "date": day,
        "amount": amount,
        "category": category,
        "description": description,
        "type": "income",
    })
    print("Income recorded.")


def add_expense(transactions):
    """Record one expense entry."""
    day, amount, category, description = read_details()
    transactions.append({
        "date": day,
        "amount": amount,
        "category": category,
        "description": description,
        "type": "expense",
    })
    print("Expense recorded.")


def list_transactions(transactions):
    """Print one line for each stored entry."""
    if not transactions:
        print("No transactions yet.")
        return
    for item in transactions:
        print(f"{item['date']} | {item['type']} | Rs {item['amount']:.2f} | "
              f"{item['category']} | {item['description']}")


def show_summary(transactions):
    """Total each type before subtracting expenses."""
    if not transactions:
        print("No transactions yet.")
        return
    income = Decimal("0")
    expenses = Decimal("0")
    for item in transactions:
        if item['type'] == "income":
            income += item['amount']
        else:
            expenses += item['amount']
    print(f"Income: Rs {income:.2f}")
    print(f"Expenses: Rs {expenses:.2f}")
    print(f"Balance: Rs {income - expenses:.2f}")


def main():
    """Run the menu until the user exits."""
    print("=" * 40)
    print("WELCOME TO BUDGET TRACKER")
    print("=" * 40)
    transactions = []
    while True:
        choice = show_menu()
        if choice == "1":
            add_income(transactions)
        elif choice == "2":
            add_expense(transactions)
        elif choice == "3":
            list_transactions(transactions)
        elif choice == "4":
            show_summary(transactions)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a listed number.")


if __name__ == "__main__":
    main()
