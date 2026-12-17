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


class Transaction:
    """One recorded movement of money."""

    def __init__(self, day, amount, category, description, kind):
        self.date = day
        self.amount = amount
        self.category = category
        self.description = description
        self.type = kind


class Income(Transaction):
    """Money received."""

    def __init__(self, day, amount, category, description):
        super().__init__(day, amount, category, description, "income")


class Expense(Transaction):
    """Money spent."""

    def __init__(self, day, amount, category, description):
        super().__init__(day, amount, category, description, "expense")


class BudgetTracker:
    """Keep related transactions and calculations together."""

    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        """Store one transaction."""
        self.transactions.append(transaction)

    def list_transactions(self, kind=None):
        """Print one line for each stored entry."""
        if not self.transactions:
            print("No transactions yet.")
            return
        matches = [item for item in self.transactions
                   if kind is None or item.type == kind]
        if not matches:
            print("No matching transactions.")
        for item in matches:
            print(f"{item.date} | {item.type} | Rs {item.amount:.2f} | "
                  f"{item.category} | {item.description}")


    def show_summary(self):
        """Total each type before subtracting expenses."""
        if not self.transactions:
            print("No transactions yet.")
            return
        income = Decimal("0")
        expenses = Decimal("0")
        for item in self.transactions:
            if item.type == "income":
                income += item.amount
            else:
                expenses += item.amount
        print(f"Income: Rs {income:.2f}")
        print(f"Expenses: Rs {expenses:.2f}")
        print(f"Balance: Rs {income - expenses:.2f}")


def show_menu():
    """Display options and return the cleaned choice."""
    print("\nMAIN MENU")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. List Transactions")
    print("4. Show Summary")
    print("5. Filter by type")
    print("0. Exit")
    return input("Enter your choice: ").strip()


def read_details():
    """Collect the four fields shared by both actions."""
    day = read_date()
    amount = read_amount()
    category = read_text("Category: ")
    description = read_text("Description: ")
    return day, amount, category, description


def add_income(tracker):
    """Record one income entry."""
    day, amount, category, description = read_details()
    entry = Income(day, amount, category, description)
    tracker.add_transaction(entry)
    print("Income recorded.")


def add_expense(tracker):
    """Record one expense entry."""
    day, amount, category, description = read_details()
    entry = Expense(day, amount, category, description)
    tracker.add_transaction(entry)
    print("Expense recorded.")


def main():
    """Run the menu until the user exits."""
    print("=" * 40)
    print("WELCOME TO BUDGET TRACKER")
    print("=" * 40)
    tracker = BudgetTracker()
    while True:
        choice = show_menu()
        if choice == "1":
            add_income(tracker)
        elif choice == "2":
            add_expense(tracker)
        elif choice == "3":
            tracker.list_transactions()
        elif choice == "4":
            tracker.show_summary()
        elif choice == "5":
            kind = input("Type (income/expense): ").strip().lower()
            if kind in ("income", "expense"):
                tracker.list_transactions(kind)
            else:
                print("Choose income or expense.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a listed number.")


if __name__ == "__main__":
    main()