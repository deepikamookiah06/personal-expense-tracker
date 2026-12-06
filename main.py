
import json
import os
from datetime import date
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

    expense_date = date.today().isoformat()
    expenses.append([category, name, amount, expense_date])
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

    if len(expense) > 3:
        print("Date:", expense[3])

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
            # Delete an expense
def delete_expense(expenses):
    print("\n====== DELETE EXPENSE ======")

    if len(expenses) == 0:
        print("No expenses available to delete.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(index, ".", expense[0], "-", expense[1], ": Rs.", expense[2])

    try:
        choice = int(input("Enter the expense number to delete: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number!")
            return

        deleted_expense = expenses.pop(choice - 1)
        save_expenses(expenses)

        print("Deleted successfully:", deleted_expense[1])

    except ValueError:
        print("Please enter a valid number!")
    # Edit an existing expense
def edit_expense(expenses):
    print("\n====== EDIT EXPENSE ======")

    if len(expenses) == 0:
        print("No expenses available to edit.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(index, ".", expense[0], "-", expense[1], ": Rs.", expense[2])

    try:
        choice = int(input("Enter the expense number to edit: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number!")
            return

        expense = expenses[choice - 1]

        print("\nEnter the new details:")

        category = input("New category: ").strip()
        name = input("New expense name: ").strip()
        amount = float(input("New amount: "))

        if not category or not name:
            print("Category and name cannot be empty.")
            return

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        expense[0] = category
        expense[1] = name
        expense[2] = amount

        save_expenses(expenses)

        print("Expense updated successfully!")

    except ValueError:
        print("Please enter valid details!")
    # Show monthly spending report
def monthly_report(expenses):
    print("\n====== MONTHLY SPENDING REPORT ======")

    monthly_totals = {}

    for expense in expenses:

        # Check whether the expense has a date
        if len(expense) > 3:

            month = expense[3][:7]
            amount = expense[2]

            if month in monthly_totals:
                monthly_totals[month] += amount
            else:
                monthly_totals[month] = amount

    if not monthly_totals:
        print("No dated expenses available.")
        return

    for month, amount in sorted(monthly_totals.items()):
        print(month, ": Rs.", amount)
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
        print("4. Delete Expense")
        print("5. Edit Expense")
        print("6. Monthly Spending Report")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_report(expenses)

        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            edit_expense(expenses)

        elif choice == "6":
            monthly_report(expenses)

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    main()




