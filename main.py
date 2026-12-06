
import json
import os

# =================================
# PERSONAL EXPENSE TRACKER
# =================================

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


# Load saved expenses
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read saved expenses.")
            return []
    return []


# Save expenses
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense(expenses):
    print("\n====== ADD EXPENSE ======")

    category = input("Enter category (Food/Travel/Shopping): ").strip()
    name = input("Enter expense name: ").strip()

    if not category or not name:
        print("Category and expense name cannot be empty.")
        return

    try:
        amount = float(input("Enter expense amount: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    expenses.append([category, name, amount])
    save_expenses(expenses)

    print("Expense added and saved successfully!")


# View all expenses and total amount
def view_expenses(expenses):
    print("\n====== YOUR EXPENSES ======")

    if len(expenses) == 0:
        print("No expenses added yet.")
        return

    total = 0

    for expense in expenses:
        print(
            expense[0],
            "-",
            expense[1],
            ": Rs.",
            expense[2]
        )

        total += expense[2]

    print("-----------------------------")
    print("TOTAL SPENDING: Rs.", total)


# Show total and category-wise report
def show_report(expenses):
    print("\n====== SPENDING REPORT ======")

    total = 0
    category_totals = {}

    for expense in expenses:
        category = expense[0].title()
        amount = expense[2]

        total += amount

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("TOTAL SPENDING: Rs.", total)

    print("\n====== CATEGORY-WISE SPENDING ======")

    if not category_totals:
        print("No expenses available.")
    else:
        for category, amount in category_totals.items():
            print(category, ": Rs.", amount)


# Main program
def main():

    expenses = load_expenses()

    print("================================")
    print("     PERSONAL EXPENSE TRACKER")
    print("================================")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spending")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_report(expenses)

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    main()




