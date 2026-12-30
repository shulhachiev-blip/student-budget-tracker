
import csv
import os
from collections import defaultdict

FILE_NAME = "expenses.csv"


def add_expense():
    category = input("Category: ").strip()

    try:
        amount = float(input("Amount (€): "))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    description = input("Description: ").strip()

    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(["Category", "Amount", "Description"])

        writer.writerow([category, amount, description])

    print("Expense added successfully!")


def show_expenses():
    if not os.path.isfile(FILE_NAME):
        print("No expenses recorded yet.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))



def show_summary():
    if not os.path.isfile(FILE_NAME):
        print("No expenses recorded yet.")
        return

    totals = defaultdict(float)

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])
            totals[category] += amount

    if not totals:
        print("No expenses recorded yet.")
        return

    print("\n--- Spending by Category ---")

    grand_total = sum(totals.values())
    max_amount = max(totals.values())

    for category, amount in sorted(
        totals.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        bar_length = int(amount / max_amount * 20)
        bar = "█" * bar_length

        print(f"{category:<15} €{amount:>8.2f}  {bar}")

    print("-" * 45)
    print(f"Total expenses: €{grand_total:.2f}")

    totals = defaultdict(float)

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])
            totals[category] += amount

    if not totals:
        print("No expenses recorded yet.")
        return

    print("\n--- Expense Summary ---")

    grand_total = sum(totals.values())

    for category, amount in sorted(totals.items()):
        print(f"{category}: €{amount:.2f}")

    print("-----------------------")
    print(f"Total expenses: €{grand_total:.2f}")


def main():
    while True:
        print("\n--- Student Budget Tracker ---")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. View summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
