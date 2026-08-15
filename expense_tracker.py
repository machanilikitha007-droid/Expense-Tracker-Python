expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expenses.append({
        "name": name,
        "amount": amount
    })

    print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\n===== Expenses =====")

    total = 0

    for i, expense in enumerate(expenses, 1):
        print(i, ".", expense["name"], "-", expense["amount"])
        total += expense["amount"]

    print("--------------------")
    print("Total Expense:", total)

def delete_expense():
    if not expenses:
        print("No expenses found.")
        return

    view_expenses()

    number = int(input("Enter expense number to delete: "))

    if 1 <= number <= len(expenses):
        expenses.pop(number - 1)
        print("Expense deleted successfully!")
    else:
        print("Invalid expense number.")

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
