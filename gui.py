
import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import date

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv

BUDGET_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "budget.json"
)

FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "expenses.json"
)

PURPLE = "#6C3BDB"
BLUE = "#2878E5"
WHITE = "#FFFFFF"
DARK = "#26324A"


# Load Monthly Budget
def load_budget():
    if os.path.exists(BUDGET_FILE):
        try:
            with open(BUDGET_FILE, "r") as file:
                data = json.load(file)
                return float(data.get("monthly_budget", 0))
        except (OSError, json.JSONDecodeError, ValueError):
            return 0

    return 0


# Save Monthly Budget
def save_budget(amount):
    try:
        with open(BUDGET_FILE, "w") as file:
            json.dump(
                {"monthly_budget": amount},
                file,
                indent=4
            )
        return True
    except OSError:
        messagebox.showerror("Error", "Could not save budget!")
        return False


# Load expenses
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (OSError, json.JSONDecodeError):
            messagebox.showerror("Error", "Could not read expenses!")
            return []
    return []


# Save expenses
def save_expenses(expenses):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)
        return True
    except OSError:
        messagebox.showerror("Error", "Could not save expenses!")
        return False


# Main window
root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("750x850")
root.resizable(False, False)


# Gradient background
canvas = tk.Canvas(root, highlightthickness=0)
canvas.pack(fill="both", expand=True)


def create_gradient(event=None):
    canvas.delete("gradient")

    width = root.winfo_width()
    height = root.winfo_height()

    r1, g1, b1 = (108, 59, 219)
    r2, g2, b2 = (40, 120, 229)

    for i in range(height):
        ratio = i / max(height, 1)

        r = int(r1 + (r2 - r1) * ratio)
        g = int(g1 + (g2 - g1) * ratio)
        b = int(b1 + (b2 - b1) * ratio)

        color = f"#{r:02x}{g:02x}{b:02x}"

        canvas.create_line(
            0, i, width, i,
            fill=color,
            tags="gradient"
        )

    canvas.tag_lower("gradient")


root.bind("<Configure>", create_gradient)


# Dashboard title
canvas.create_text(
    375, 55,
    text="PERSONAL EXPENSE TRACKER",
    font=("Arial", 24, "bold"),
    fill=WHITE
)

canvas.create_text(
    375, 95,
    text="Manage your money. Track your spending.",
    font=("Arial", 12),
    fill="#E6E0FF"
)


# Summary card
summary_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=15
)

canvas.create_window(
    375, 155,
    window=summary_frame,
    width=520,
    height=95
)


total_label = tk.Label(
    summary_frame,
    text="Total Spending: Rs. 0",
    font=("Arial", 15, "bold"),
    fg=PURPLE,
    bg=WHITE
)
total_label.pack(pady=5)


count_label = tk.Label(
    summary_frame,
    text="Total Transactions: 0",
    font=("Arial", 12),
    fg=DARK,
    bg=WHITE
)
count_label.pack(pady=5)


# Update summary
def update_summary():
    expenses = load_expenses()

    total = sum(expense[2] for expense in expenses)
    count = len(expenses)

    total_label.config(
        text=f"Total Spending: Rs. {total:.2f}"
    )

    count_label.config(
        text=f"Total Transactions: {count}"
    )


# Add Expense
def open_add_expense():
    add_window = tk.Toplevel(root)
    add_window.title("Add Expense")
    add_window.geometry("400x450")
    add_window.configure(bg="#F4F1FF")

    tk.Label(
        add_window,
        text="ADD NEW EXPENSE",
        font=("Arial", 16, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)

    tk.Label(add_window, text="Expense Name:", bg="#F4F1FF").pack()
    name_entry = tk.Entry(add_window, width=30)
    name_entry.pack(pady=8)

    tk.Label(add_window, text="Category:", bg="#F4F1FF").pack()
    category_entry = tk.Entry(add_window, width=30)
    category_entry.pack(pady=8)

    tk.Label(add_window, text="Amount (Rs.):", bg="#F4F1FF").pack()
    amount_entry = tk.Entry(add_window, width=30)
    amount_entry.pack(pady=8)

    def save_new_expense():
        name = name_entry.get().strip()
        category = category_entry.get().strip()
        amount_text = amount_entry.get().strip()

        if not name or not category or not amount_text:
            messagebox.showerror("Error", "Please fill in all fields!")
            return

        try:
            amount = float(amount_text)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid amount!")
            return

        if amount <= 0:
            messagebox.showerror(
                "Error", "Amount must be greater than zero!"
            )
            return

        expenses = load_expenses()

        expenses.append([
            category,
            name,
            amount,
            date.today().isoformat()
        ])

        if save_expenses(expenses):
            update_summary()

            # Check the current month's budget after saving the expense.
            budget = load_budget()
            spent = calculate_monthly_spending()

            if budget > 0 and spent >= budget:
                messagebox.showwarning(
                    "Budget Alert",
                    "Your monthly budget has been reached or exceeded!\n\n"
                    f"Budget: Rs. {budget:.2f}\n"
                    f"Spent: Rs. {spent:.2f}\n"
                    f"Exceeded by: Rs. {max(0, spent - budget):.2f}"
                )

            messagebox.showinfo("Success", "Expense saved successfully!")
            add_window.destroy()

    tk.Button(
        add_window,
        text="Save Expense",
        bg=PURPLE,
        fg=WHITE,
        command=save_new_expense,
        width=20
    ).pack(pady=25)

# Filter Expenses by Date
def filter_by_date():
    expenses = load_expenses()

    filter_window = tk.Toplevel(root)
    filter_window.title("Filter Expenses by Date")
    filter_window.geometry("500x450")
    filter_window.configure(bg="#F4F1FF")

    tk.Label(
        filter_window,
        text="FILTER EXPENSES BY DATE",
        font=("Arial", 16, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)

    tk.Label(
        filter_window,
        text="Enter date (YYYY-MM-DD):",
        bg="#F4F1FF"
    ).pack(pady=5)

    date_entry = tk.Entry(filter_window, width=25)
    date_entry.pack(pady=10)

    results_frame = tk.Frame(filter_window, bg="#F4F1FF")
    results_frame.pack(fill="both", expand=True, padx=15, pady=10)

    def search_date():
        selected_date = date_entry.get().strip()

        try:
            date.fromisoformat(selected_date)
        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please enter the date in YYYY-MM-DD format."
            )
            return

        for widget in results_frame.winfo_children():
            widget.destroy()

        matches = [
            expense for expense in expenses
            if len(expense) > 3 and expense[3] == selected_date
        ]

        if not matches:
            tk.Label(
                results_frame,
                text="No expenses found for this date.",
                bg="#F4F1FF"
            ).pack(pady=10)
            return

        total = 0

        for expense in matches:
            total += expense[2]

            tk.Label(
                results_frame,
                text=f"{expense[0]} - {expense[1]} : Rs. {expense[2]}",
                bg="#F4F1FF",
                fg=DARK
            ).pack(pady=5)

        tk.Label(
            results_frame,
            text=f"Total: Rs. {total:.2f}",
            font=("Arial", 12, "bold"),
            bg="#F4F1FF",
            fg=PURPLE
        ).pack(pady=10)

    tk.Button(
        filter_window,
        text="Filter",
        bg=PURPLE,
        fg=WHITE,
        command=search_date,
        width=15
    ).pack(pady=10)


# Search Expenses
def search_expenses():
    expenses = load_expenses()

    if not expenses:
        messagebox.showinfo("No Data", "No expenses available!")
        return

    search_window = tk.Toplevel(root)
    search_window.title("Search Expenses")
    search_window.geometry("550x450")
    search_window.configure(bg="#F4F1FF")

    tk.Label(
        search_window,
        text="SEARCH YOUR EXPENSES",
        font=("Arial", 16, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)

    search_entry = tk.Entry(
        search_window,
        width=35,
        font=("Arial", 12)
    )
    search_entry.pack(pady=10)

    results_frame = tk.Frame(search_window, bg="#F4F1FF")
    results_frame.pack(fill="both", expand=True, padx=15, pady=10)

    def perform_search():
        query = search_entry.get().strip().lower()

        for widget in results_frame.winfo_children():
            widget.destroy()

        if not query:
            tk.Label(
                results_frame,
                text="Please enter a search word.",
                bg="#F4F1FF"
            ).pack()
            return

        matches = [
            expense for expense in expenses
            if query in expense[0].lower()
            or query in expense[1].lower()
        ]

        if not matches:
            tk.Label(
                results_frame,
                text="No matching expenses found!",
                bg="#F4F1FF"
            ).pack(pady=10)
            return

        for expense in matches:
            text = (
                f"{expense[0]} - {expense[1]} "
                f": Rs. {expense[2]}"
            )

            if len(expense) > 3:
                text += f" | {expense[3]}"

            tk.Label(
                results_frame,
                text=text,
                bg="#F4F1FF",
                fg=DARK
            ).pack(pady=6)

    tk.Button(
        search_window,
        text="Search",
        bg=PURPLE,
        fg=WHITE,
        command=perform_search,
        width=15
    ).pack(pady=15)


# View Expenses
def view_expenses():
    expenses = load_expenses()

    window = tk.Toplevel(root)
    window.title("View Expenses")
    window.geometry("600x450")
    window.configure(bg="#F4F1FF")

    tk.Label(
        window,
        text="YOUR EXPENSES",
        font=("Arial", 16, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)

    if not expenses:
        tk.Label(
            window,
            text="No expenses added yet.",
            bg="#F4F1FF"
        ).pack()
        return

    total = 0

    for expense in expenses:
        category, name, amount = expense[:3]
        total += amount

        text = f"{category} - {name} : Rs. {amount}"

        if len(expense) > 3:
            text += f" | {expense[3]}"

        tk.Label(
            window,
            text=text,
            bg="#F4F1FF",
            fg=DARK
        ).pack(pady=6)

    tk.Label(
        window,
        text=f"TOTAL SPENDING: Rs. {total:.2f}",
        font=("Arial", 15, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)


# Category-wise Spending Chart
def category_chart():
    expenses = load_expenses()

    category_totals = {}

    for expense in expenses:
        category = expense[0]
        amount = expense[2]

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    if not category_totals:
        messagebox.showinfo(
            "No Data",
            "Add some expenses before viewing the chart!"
        )
        return

    chart_window = tk.Toplevel(root)
    chart_window.title("Category-wise Spending")
    chart_window.geometry("650x550")
    chart_window.configure(bg="#F4F1FF")

    figure, axis = plt.subplots(figsize=(7, 5))

    axis.pie(
        category_totals.values(),
        labels=category_totals.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    axis.set_title(
        "Category-wise Spending",
        fontsize=16,
        fontweight="bold"
    )

    figure.tight_layout()

    chart_canvas = FigureCanvasTkAgg(
        figure,
        master=chart_window
    )

    chart_canvas.draw()

    chart_canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )

    def close_chart():
        plt.close(figure)
        chart_window.destroy()

    chart_window.protocol("WM_DELETE_WINDOW", close_chart)

# Export Expenses to CSV
def export_csv():
    expenses = load_expenses()

    if not expenses:
        messagebox.showinfo(
            "No Data",
            "There are no expenses to export!"
        )
        return

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "expenses_export.csv"
    )

    try:
        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Category",
                "Expense Name",
                "Amount",
                "Date"
            ])

            for expense in expenses:
                writer.writerow([
                    expense[0],
                    expense[1],
                    expense[2],
                    expense[3] if len(expense) > 3 else "Not available"
                ])

        messagebox.showinfo(
            "Export Successful",
            f"Expenses exported successfully!\n\nSaved at:\n{file_path}"
        )

    except OSError as error:
        messagebox.showerror(
            "Export Error",
            f"Could not export expenses:\n{error}"
        )


# Set Monthly Budget
def set_monthly_budget():
    budget_window = tk.Toplevel(root)
    budget_window.title("Set Monthly Budget")
    budget_window.geometry("400x300")
    budget_window.configure(bg="#F4F1FF")

    tk.Label(
        budget_window,
        text="SET YOUR MONTHLY BUDGET",
        font=("Arial", 16, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=25)

    tk.Label(
        budget_window,
        text="Enter your preferred monthly budget (Rs.):",
        bg="#F4F1FF",
        fg=DARK
    ).pack(pady=10)

    budget_entry = tk.Entry(
        budget_window,
        width=25,
        font=("Arial", 13)
    )
    budget_entry.pack(pady=10)

    current_budget = load_budget()

    if current_budget > 0:
        budget_entry.insert(0, str(current_budget))

    def save_new_budget():
        try:
            amount = float(budget_entry.get())

            if amount <= 0:
                messagebox.showerror(
                    "Invalid Budget",
                    "Budget must be greater than zero!"
                )
                return

            if save_budget(amount):
                messagebox.showinfo(
                    "Success",
                    f"Monthly budget set to Rs. {amount:.2f}"
                )
                budget_window.destroy()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number!"
            )

    tk.Button(
        budget_window,
        text="Save Budget",
        bg=PURPLE,
        fg=WHITE,
        command=save_new_budget,
        width=18
    ).pack(pady=25)


# Calculate spending for the current month
def calculate_monthly_spending():
    current_month = date.today().strftime("%Y-%m")
    total_spent = 0

    expenses = load_expenses()

    for expense in expenses:
        if len(expense) > 3 and expense[3].startswith(current_month):
            total_spent += float(expense[2])

    return total_spent


# Show Monthly Budget Status with Progress Bar
def show_budget_status():
    budget = load_budget()

    if budget <= 0:
        messagebox.showinfo(
            "Monthly Budget",
            "Please set your monthly budget first!"
        )
        return

    spent = calculate_monthly_spending()
    remaining = budget - spent

    percentage = (spent / budget) * 100
    progress_value = min(percentage, 100)

    status_window = tk.Toplevel(root)
    status_window.title("Monthly Budget Status")
    status_window.geometry("450x350")
    status_window.configure(bg="#F4F1FF")

    tk.Label(
        status_window,
        text="YOUR MONTHLY BUDGET",
        font=("Arial", 17, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)

    tk.Label(
        status_window,
        text=f"Monthly Budget: Rs. {budget:.2f}",
        font=("Arial", 12),
        bg="#F4F1FF",
        fg=DARK
    ).pack(pady=8)

    tk.Label(
        status_window,
        text=f"Amount Spent: Rs. {spent:.2f}",
        font=("Arial", 12, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=8)

    tk.Label(
        status_window,
        text=f"Remaining: Rs. {max(0, remaining):.2f}",
        font=("Arial", 12),
        bg="#F4F1FF",
        fg=DARK
    ).pack(pady=8)

    progress = ttk.Progressbar(
        status_window,
        orient="horizontal",
        length=320,
        mode="determinate",
        maximum=100,
        value=progress_value
    )
    progress.pack(pady=15)

    tk.Label(
        status_window,
        text=f"{percentage:.1f}% of your budget used",
        font=("Arial", 11, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=5)

    if spent >= budget:
        status_text = "Budget exceeded! Be careful with spending."
        status_color = "#D32F2F"
    else:
        status_text = "You are within your monthly budget!"
        status_color = "#228B22"

    tk.Label(
        status_window,
        text=status_text,
        font=("Arial", 11, "bold"),
        bg="#F4F1FF",
        fg=status_color
    ).pack(pady=12)


# Monthly Report
def monthly_report():
    expenses = load_expenses()

    window = tk.Toplevel(root)
    window.title("Monthly Report")
    window.geometry("400x350")
    window.configure(bg="#F4F1FF")

    tk.Label(
        window,
        text="MONTHLY SPENDING REPORT",
        font=("Arial", 15, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=20)

    monthly_totals = {}

    for expense in expenses:
        if len(expense) > 3:
            month = expense[3][:7]
            monthly_totals[month] = (
                monthly_totals.get(month, 0) + expense[2]
            )

    if not monthly_totals:
        tk.Label(
            window,
            text="No dated expenses available.",
            bg="#F4F1FF"
        ).pack()
        return

    for month, amount in sorted(monthly_totals.items()):
        tk.Label(
            window,
            text=f"{month} : Rs. {amount:.2f}",
            font=("Arial", 12),
            bg="#F4F1FF",
            fg=DARK
        ).pack(pady=8)

# Delete Expense
def delete_expense():
    expenses = load_expenses()

    if not expenses:
        messagebox.showinfo(
            "No Expenses",
            "There are no expenses to delete!"
        )
        return

    delete_window = tk.Toplevel(root)
    delete_window.title("Delete Expense")
    delete_window.geometry("500x500")
    delete_window.configure(bg="#F4F1FF")

    tk.Label(
        delete_window,
        text="SELECT AN EXPENSE TO DELETE",
        font=("Arial", 15, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=15)

    listbox = tk.Listbox(
        delete_window,
        width=55,
        height=15,
        font=("Arial", 10)
    )
    listbox.pack(pady=10)

    for index, expense in enumerate(expenses):
        expense_date = (
            expense[3] if len(expense) > 3 else "No date"
        )

        listbox.insert(
            tk.END,
            f"{index + 1}. {expense[1]} | {expense[0]} | "
            f"Rs. {float(expense[2]):.2f} | {expense_date}"
        )

    def confirm_delete():
        selected = listbox.curselection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an expense first!"
            )
            return

        index = selected[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this expense?"
        )

        if confirm:
            expenses.pop(index)
            save_expenses(expenses)
            update_summary()

            messagebox.showinfo(
                "Deleted",
                "Expense deleted successfully!"
            )

            delete_window.destroy()

    tk.Button(
        delete_window,
        text="Delete Selected Expense",
        bg="#D32F2F",
        fg=WHITE,
        command=confirm_delete,
        width=25
    ).pack(pady=15)


# Edit Expense
def edit_expense():
    expenses = load_expenses()

    if not expenses:
        messagebox.showinfo(
            "No Expenses",
            "There are no expenses to edit!"
        )
        return

    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Expense")
    edit_window.geometry("500x550")
    edit_window.configure(bg="#F4F1FF")

    tk.Label(
        edit_window,
        text="SELECT AN EXPENSE TO EDIT",
        font=("Arial", 15, "bold"),
        bg="#F4F1FF",
        fg=PURPLE
    ).pack(pady=15)

    listbox = tk.Listbox(
        edit_window,
        width=55,
        height=12,
        font=("Arial", 10)
    )
    listbox.pack(pady=10)

    for index, expense in enumerate(expenses):
        listbox.insert(
            tk.END,
            f"{index + 1}. {expense[1]} | {expense[0]} | "
            f"Rs. {float(expense[2]):.2f}"
        )

    def open_edit_form():
        selected = listbox.curselection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an expense first!"
            )
            return

        index = selected[0]
        expense = expenses[index]

        form_window = tk.Toplevel(edit_window)
        form_window.title("Update Expense")
        form_window.geometry("400x400")
        form_window.configure(bg="#F4F1FF")

        tk.Label(
            form_window,
            text="UPDATE EXPENSE DETAILS",
            font=("Arial", 14, "bold"),
            bg="#F4F1FF",
            fg=PURPLE
        ).pack(pady=15)

        tk.Label(
            form_window,
            text="Expense Name:",
            bg="#F4F1FF"
        ).pack(pady=5)

        name_entry = tk.Entry(form_window, width=30)
        name_entry.pack()
        name_entry.insert(0, expense[1])

        tk.Label(
            form_window,
            text="Category:",
            bg="#F4F1FF"
        ).pack(pady=5)

        category_entry = tk.Entry(form_window, width=30)
        category_entry.pack()
        category_entry.insert(0, expense[0])

        tk.Label(
            form_window,
            text="Amount:",
            bg="#F4F1FF"
        ).pack(pady=5)

        amount_entry = tk.Entry(form_window, width=30)
        amount_entry.pack()
        amount_entry.insert(0, str(expense[2]))

        def save_changes():
            name = name_entry.get().strip()
            category = category_entry.get().strip()
            amount_text = amount_entry.get().strip()

            if not name or not category or not amount_text:
                messagebox.showerror(
                    "Invalid Input",
                    "Please fill in all fields!"
                )
                return

            try:
                amount = float(amount_text)

                if amount <= 0:
                    messagebox.showerror(
                        "Invalid Amount",
                        "Amount must be greater than zero!"
                    )
                    return

            except ValueError:
                messagebox.showerror(
                    "Invalid Amount",
                    "Please enter a valid number!"
                )
                return

            expenses[index][0] = category
            expenses[index][1] = name
            expenses[index][2] = amount

            save_expenses(expenses)
            update_summary()

            messagebox.showinfo(
                "Success",
                "Expense updated successfully!"
            )

            form_window.destroy()
            edit_window.destroy()

        tk.Button(
            form_window,
            text="Save Changes",
            bg=PURPLE,
            fg=WHITE,
            command=save_changes,
            width=20
        ).pack(pady=20)

    tk.Button(
        edit_window,
        text="Edit Selected Expense",
        bg=PURPLE,
        fg=WHITE,
        command=open_edit_form,
        width=25
    ).pack(pady=15)


# Create Dashboard Buttons
def create_button(text, command, y_position):
    button = tk.Button(
        root,
        text=text,
        font=("Arial", 11, "bold"),
        bg=PURPLE,
        fg=WHITE,
        activebackground="#6A4BC3",
        activeforeground=WHITE,
        width=28,
        height=1,
        relief="flat",
        command=command,
        cursor="hand2"
    )

    canvas.create_window(
        375,
        y_position,
        window=button
    )


# Dashboard Buttons
create_button("➕ Add Expense", open_add_expense, 235)
create_button("📋 View Expenses", view_expenses, 285)
create_button("🔍 Search Expenses", search_expenses, 335)
create_button("📅 Filter by Date", filter_by_date, 385)
create_button("💰 Set Monthly Budget", set_monthly_budget, 435)
create_button("📈 Budget Status", show_budget_status, 485)
create_button("📊 Monthly Report", monthly_report, 535)
create_button("🥧 Category Chart", category_chart, 585)
create_button("📁 Export CSV", export_csv, 635)
create_button("🗑️ Delete Expense", delete_expense, 685)
create_button("✏️ Edit Expense", edit_expense, 735)

# Footer
canvas.create_text(
    375,
    800,
    text="Manage your money. Build better habits. 💜",
    font=("Arial", 10, "italic"),
    fill=WHITE
)

# Update dashboard and start application
update_summary()
root.mainloop()

          
