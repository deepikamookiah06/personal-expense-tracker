# 💰 Personal Expense Tracker

A Python-based Personal Expense Tracker with both a command-line interface and a graphical user interface (GUI). It helps users manage daily expenses, monitor monthly budgets, and understand their spending habits.

## ✨ Features

- Add, view, edit, and delete expenses
- Date-wise expense tracking
- Search expenses by name or category
- Filter expenses by date
- Monthly spending reports
- Category-wise spending analysis with pie charts
- Set a monthly budget
- Automatic budget-exceeded alerts
- Visual monthly budget progress bar
- Export expense records to CSV
- Store expense data locally using JSON files

## 🛠️ Technologies Used

- Python
- Tkinter – Graphical User Interface
- Matplotlib – Expense charts
- JSON – Local data storage
- CSV – Expense export
- Git and GitHub – Version control

## 📂 Project Structure

```text
personal-expense-tracker/
│
├── main.py
├── gui.py
├── README.md
├── .gitignore
├── expenses.json
├── budget.json
└── expenses_export.csv
```

Note: Personal data files are excluded from GitHub using `.gitignore`.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/deepikamookiah06/personal-expense-tracker.git
```

### 2. Open the project folder

```bash
cd personal-expense-tracker
```

### 3. Install the required library

```bash
py -m pip install matplotlib
```

### 4. Run the application

**Graphical User Interface:**

```bash
py gui.py
```

**Command-Line Interface:**

```bash
py main.py
```

## 📸 Application Preview

![Personal Expense Tracker](expense-tracker.png)

## 🔒 Data Privacy

Expense records, monthly budget information, and CSV exports are stored locally. These personal data files are excluded from Git tracking.

## 👩‍💻 Author

**Deepika Mookiah**

GitHub: [@deepikamookiah06](https://github.com/deepikamookiah06)

---

*Built with Python to encourage smarter spending and better financial habits.* 💜