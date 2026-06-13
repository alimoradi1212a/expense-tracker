print("=" * 40)
print("Expense Tracker")
print("Created by Ali Moradi")
print("=" * 40)

expenses = []


def add_expense():
    amount = input("Enter amount: ").strip()
    category = input("Enter category (food, transport, etc): ").strip()
    description = input("Enter description: ").strip()

    if not amount.isdigit():
        print("Amount must be a number!\n")
        return

    expense = {
        "amount": int(amount),
        "category": category,
        "description": description
    }

    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses found.\n")
        return

    total = 0

    print("\n--- Expenses List ---")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['category']} | {exp['amount']} | {exp['description']}")
        total += exp['amount']

    print("-" * 30)
    print(f"Total Expenses: {total}\n")


def save_expenses():
    try:
        with open("expenses.txt", "w", encoding="utf-8") as file:
            for exp in expenses:
                file.write(f"{exp['amount']},{exp['category']},{exp['description']}\n")

        print("Data saved successfully!\n")

    except Exception as e:
        print("Error saving file:", e)


def load_expenses():
    try:
        with open("expenses.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                try:
                    amount, category, description = line.split(",")

                    expenses.append({
                        "amount": int(amount),
                        "category": category,
                        "description": description
                    })

                except ValueError:
                    print("Skipping invalid record.")

    except FileNotFoundError:
        pass


def menu():
    load_expenses()

    while True:
        print("===== MENU =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Save Data")
        print("4. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            save_expenses()

        elif choice == "4":
            save_expenses()
            print("Goodbye!")
            break

        else:
            print("Invalid choice!\n")


menu()