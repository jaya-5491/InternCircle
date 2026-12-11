
import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"


def add_expense():
    print("\n--- Add Expense ---")

    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount (Rs): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    expense = {
        "Date": date.today().isoformat(),
        "Category": category,
        "Description": description,
        "Amount": amount
    }

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Date", "Category", "Description", "Amount"]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(expense)

    print("Expense added successfully!")


def view_expenses():
    print("\n--- All Expenses ---")

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(
            f"Date: {expense['Date']} | "
            f"Category: {expense['Category']} | "
            f"Description: {expense['Description']} | "
            f"Amount: Rs.{float(expense['Amount']):.2f}"
        )


def filter_expenses():
    print("\n--- Filter Expenses ---")

    category = input("Enter category to filter: ").strip().lower()

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        found = False

        for expense in reader:
            if expense["Category"].lower() == category:
                print(expense)
                found = True

        if not found:
            print("No expenses found in this category.")


def category_summary():
    print("\n--- Category Summary ---")

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    summary = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("No expenses recorded.")
        return

    for category, total in summary.items():
        print(f"{category}: Rs.{total:.2f}")

    print("-" * 30)
    print(f"Total Expenses: Rs.{sum(summary.values()):.2f}")


def main():
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
