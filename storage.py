import csv

from models import Expense

EXPENSE_FILE = "expenses.csv"


def save_expenses(expenses):
    """Write all expenses to the CSV file."""
    with open(EXPENSE_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for expense in expenses:
            writer.writerow([expense.date, expense.category, expense.amount, expense.description])


def load_expenses():
    """Read expenses from the CSV file. Returns an empty list if there is no file yet."""
    expenses = []
    try:
        with open(EXPENSE_FILE, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                expenses.append(Expense(row[0], row[1], float(row[2]), row[3]))
    except FileNotFoundError:
        pass
    return expenses