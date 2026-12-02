import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
CATEGORIES = ["Food", "Transportation", "Stationery", "Entertainment", "Other"]
DATE_FORMAT = "%d-%m-%Y"


def read_positive_number(prompt, name):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue
        if value <= 0:
            print(f"Invalid input! {name} must be greater than 0.")
            continue
        return value


def load_expenses():
    expenses = []
    if not os.path.exists(FILE_NAME):
        return expenses
    with open(FILE_NAME, "r") as f:
        for row in csv.DictReader(f):
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["amount", "category", "date", "description"])
        writer.writeheader()
        writer.writerows(expenses)


def show_menu():
    print("\n===================================")
    print(" MENU")
    print("===================================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expense")
    print("4. Category-wise Summary")
    print("5. Check Budget")
    print("6. Exit")
    print("===================================")


def read_category():
    options = "/".join(CATEGORIES)
    while True:
        text = input(f"Enter category ({options}): ").strip().title()
        if text == "":
            return "Other"
        if text in CATEGORIES:
            return text
        print("Invalid category! Please choose one from the list.")


def read_date():
    while True:
        text = input("Enter date (DD-MM-YYYY): ").strip()
        if text == "":
            return datetime.now().strftime(DATE_FORMAT)
        try:
            return datetime.strptime(text, DATE_FORMAT).strftime(DATE_FORMAT)
        except ValueError:
            print("Invalid date! Please use the format DD-MM-YYYY.")


def add_expense():
    amount = read_positive_number("Enter expense amount: ", "Amount")
    category = read_category()
    date = read_date()
    description = input("Enter description: ").strip()
    print("\nExpense recorded successfully!")
    return {"amount": amount, "category": category, "date": date, "description": description}


def current_month_expenses(expenses):
    month = datetime.now().strftime("%m-%Y")
    return [e for e in expenses if e["date"][3:] == month]


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return
    print("\n----- ALL EXPENSES -----")
    print(f"{'No.':<5}{'Amount':<12}{'Category':<16}{'Date':<14}Description")
    print("-" * 60)
    for i, e in enumerate(expenses, start=1):
        amount = "₹ " + str(e["amount"])
        print(f"{i:<5}{amount:<12}{e['category']:<16}{e['date']:<14}{e['description']}")


def total_expense(expenses):
    return round(sum(e["amount"] for e in expenses), 2)


def show_total(expenses):
    print("\n----- TOTAL EXPENSE -----")
    print("Total Expense: ₹", total_expense(expenses))


def category_summary(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    print("\n----- CATEGORY-WISE SUMMARY -----")
    for category, amount in totals.items():
        print(f"{category}: ₹ {round(amount, 2)}")


def check_budget(expenses, budget):
    total = total_expense(expenses)
    print("\n----- BUDGET STATUS -----")
    print("Monthly Budget: ₹", budget)
    print("Total Expense: ₹", total)
    if total <= budget:
        print("Remaining Budget: ₹", round(budget - total, 2))
    else:
        print("Budget Exceeded by: ₹", round(total - budget, 2))


def main():
    print("===================================")
    print(" STUDENT EXPENSE TRACKER")
    print("===================================\n")

    budget = read_positive_number("Enter your monthly budget: ", "Budget")
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            expenses.append(add_expense())
            save_expenses(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(current_month_expenses(expenses))
        elif choice == "4":
            category_summary(current_month_expenses(expenses))
        elif choice == "5":
            check_budget(current_month_expenses(expenses), budget)
        elif choice == "6":
            break
        else:
            print("\nInvalid choice! Please enter a number from 1 to 6.")

    print("\nThank you for using Student Expense Tracker!")


main()
