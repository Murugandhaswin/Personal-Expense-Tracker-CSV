import csv
from datetime import datetime

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


# Create CSV file
def create_file():
    try:
        with open(FILE, "r", newline="", encoding="utf-8"):
            pass

    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


# Load expenses
def load_expenses():
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


# Add expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    print("\nAvailable Categories:")
    for category in CATEGORIES:
        print("-", category)

    category = input("Enter category: ").strip().title()

    if category not in CATEGORIES:
        print("Invalid category!")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)

    print("\nExpense added successfully!")


# View all expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("-" * 65)
    print(f"{'Date':<12} {'Category':<12} {'Description':<20} {'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<12} "
            f"{expense['description']:<20} "
            f"{float(expense['amount']):>10.2f}"
        )

    print("-" * 65)


# Filter expenses
def filter_expenses():
    print("\n===== FILTER EXPENSES =====")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    expenses = load_expenses()

    if choice == "1":
        category = input("Enter category: ").strip().title()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format!")
            return

        filtered = [
            e for e in expenses
            if e["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No matching expenses found!")
        return

    print("\nFiltered Expenses:")

    for expense in filtered:
        print(
            expense["date"],
            expense["category"],
            expense["description"],
            expense["amount"]
        )


# Expense summary
def expense_summary():
    print("\n===== EXPENSE SUMMARY =====")

    expenses = load_expenses()

    if not expenses:
        print("No expenses available!")
        return

    totals = {}

    grand_total = 0
    biggest_expense = 0

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        totals[category] = totals.get(category, 0) + amount

        grand_total += amount

        if amount > biggest_expense:
            biggest_expense = amount

    print("\nCategory-wise Spending:")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print("\nGrand Total: Rs.", round(grand_total, 2))
    print("Biggest Single Expense: Rs.", round(biggest_expense, 2))


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


main()