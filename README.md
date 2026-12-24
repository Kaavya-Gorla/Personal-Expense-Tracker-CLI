# Personal Expense Tracker CLI

A simple, lightweight command-line Expense Tracker built in Python. It allows you to record, view, search, and delete daily expenses, as well as generate total and category-wise spending summaries. All data is persisted locally in a JSON file.

## Features

- **Add Expense:** Record a new expense with an auto-generated ID, current date, category, description, and amount (with validation for positive numeric values).
- **View Expenses:** Display all recorded expenses with full details.
- **Search Expenses:** Filter expenses by category (case-insensitive).
- **Delete Expense:** Remove a specific expense by its unique ID.
- **Total Expense:** Calculate and display the sum of all recorded expenses.
- **Category Summary:** View a breakdown of total spending grouped by category.
- **Persistent Storage:** Automatically saves and loads data from `expenses.json`.

## Project Structure
'''text
Personal-expense-Tracker-CLI/
│
├── main.py              # Entry point with the interactive CLI menu
├── expense_manager.py   # Core CRUD operations (add, view, search, delete)
├── report.py            # Summary and total calculation functions
├── storage.py           # JSON file loading and saving utilities
└── expenses.json        # Auto-generated file storing expense records
'''
