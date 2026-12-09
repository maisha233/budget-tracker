from models import Expense
from storage import load_expenses, save_expenses 

CATEGORIES = ["Food", "Transport", "Rent", "Entertainment", "Other"]


def show_menu():
    print("\n--- Student Budget Tracker ---")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Quit")


def add_expense(expenses):
    date = input("Date (YYYY-MM-DD): ")
    print("Categories:", ", ".join(CATEGORIES))
    category = input("Category: ")
    try:
        amount = float(input("Amount in euros: "))
    except ValueError:
        print("Please enter a number, like 7.50")
        return
    description = input("Description: ")
    expenses.append(Expense(date, category, amount, description))
    save_expenses(expenses)
    print("Expense added!")


def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for expense in expenses:
            print(expense)


def main():
    expenses = load_expenses()
    running = True
    while running:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            running = False
        else:
            print("Invalid choice, try again.")


main()