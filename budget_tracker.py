
import csv
import os

FILE_NAME = "expenses.csv"


def add_expense():
    category = input("Category: ")
    amount = float(input("Amount (€): "))
    description = input("Description: ")

    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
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


def main():
    while True:
        print("\n--- Student Budget Tracker ---")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
