"""
Personal Expense & Budget Manager  (PS No. 30)
Programming Fundamentals and Logic Building Using Python
Concepts used: Functions, Dictionaries, CSV, Pandas

Menu:  1 Set budget | 2 Add expense | 3 Category summary | 4 Report | 5 Exit
"""

import os
from datetime import datetime

import pandas as pd

EXPENSE_FILE = "expenses.csv"   # stores all expenses
BUDGET_FILE = "budget.txt"      # stores the monthly budget
COLUMNS = ["Date", "Category", "Amount"]


# ---------------------------------------------------------------- helpers
def show_number(value):
    """Show 1000.0 as 1000 and 84.5 as 84.50 (looks cleaner)."""
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.2f}"


def is_valid_date(text):
    """Return True only if text is a real date in YYYY-MM-DD format."""
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def read_amount(text):
    """Convert text to a positive number. Return None if it is invalid."""
    try:
        amount = float(text)
    except ValueError:
        return None
    if amount <= 0:
        return None
    return amount


# ---------------------------------------------------------------- file work
def load_expenses():
    """Read expenses.csv into a DataFrame (empty one if file is missing)."""
    if os.path.exists(EXPENSE_FILE):
        return pd.read_csv(EXPENSE_FILE)
    return pd.DataFrame(columns=COLUMNS)


def load_budget():
    """Read the saved budget. Return 0 if no budget has been set."""
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE) as f:
            return float(f.read())
    return 0


def save_budget(amount):
    with open(BUDGET_FILE, "w") as f:
        f.write(str(amount))


# ---------------------------------------------------------------- menu options
def set_budget():
    """Option 1: ask for the monthly budget and save it."""
    amount = read_amount(input("Enter monthly budget: "))
    if amount is None:
        print("Invalid amount. Amount must be a positive number.")
        return
    save_budget(amount)
    print("Monthly budget set:", show_number(amount))


def show_budget_status(total, budget):
    """Print total spent, remaining and the 80% / 100% warnings."""
    if budget == 0:
        print("No budget set yet. Choose option 1 to set one.")
        return
    remaining = max(budget - total, 0)
    percent = total / budget * 100
    print(f"Total spent {show_number(total)} | Remaining {show_number(remaining)}")
    if percent > 100:
        print(f"Budget exceeded! ({percent:.2f}% of the budget used)")
    elif percent == 100:
        print(f"Budget fully used ({percent:.2f}%).")
    elif percent >= 80:
        print(f"Warning: {percent:.2f}% of the budget used.")


def add_expense():
    """Option 2: validate date and amount, then save the expense to CSV."""
    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category: ").strip().title()
    amount = read_amount(input("Enter amount: "))

    # validation (check the amount first, then the date)
    if amount is None:
        print("Invalid amount. Amount must be a positive number.")
        return
    if not is_valid_date(date):
        print("Invalid date. Use YYYY-MM-DD.")
        return
    if category == "":
        print("Category cannot be empty.")
        return

    # save using pandas
    data = load_expenses()
    new_row = pd.DataFrame([{"Date": date, "Category": category, "Amount": amount}])
    data = pd.concat([data, new_row], ignore_index=True)
    data.to_csv(EXPENSE_FILE, index=False)
    print("Expense saved.")
    show_budget_status(data["Amount"].sum(), load_budget())


def category_summary():
    """Option 3: show spending per category using groupby()."""
    data = load_expenses()
    if data.empty:
        print("No expenses recorded yet.")
        return
    totals = data.groupby("Category")["Amount"].sum()
    summary = {}                      # dictionary: category -> total
    for category, amount in totals.items():
        summary[category] = amount
    print("Category-wise spending:")
    for category in summary:
        print(f"  {category}: {show_number(summary[category])}")


def report():
    """Option 4: category-wise spending + total, remaining and warning."""
    data = load_expenses()
    if data.empty:
        print("No expenses recorded yet.")
        return
    totals = data.groupby("Category")["Amount"].sum()
    parts = [f"{cat} {show_number(amt)}" for cat, amt in totals.items()]
    print(" | ".join(parts))
    show_budget_status(data["Amount"].sum(), load_budget())


# ---------------------------------------------------------------- main program
def main():
    while True:
        print("\n===== Personal Expense & Budget Manager =====")
        print("1. Set budget")
        print("2. Add expense")
        print("3. Category summary")
        print("4. Report")
        print("5. Exit")
        try:
            choice = input("Choose an option: ").strip()
        except EOFError:              # input finished (used when testing)
            break

        if choice == "1":
            set_budget()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            report()
        elif choice == "5":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1 to 5.")


if __name__ == "__main__":
    main()
