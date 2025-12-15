# ================================
# Smart Expense Tracker (Python)
# ================================

incomes = []
expenses = []

def add_income():
    try:
        amount = float(input("Enter income amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        incomes.append(amount)
        print("Income added successfully!")
    except ValueError:
        print("Please enter a valid number.")

def add_expense():
    try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        category = input("Enter category (Food, Travel, Rent, etc): ").strip()
        if category == "":
            print("Category cannot be empty.")
            return

        expense = {
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense added successfully!")
    except ValueError:
        print("Please enter a valid number.")

def view_summary():
    total_income = sum(incomes)
    total_expense = sum(exp["amount"] for exp in expenses)
    balance = total_income - total_expense

    print("\n========== SUMMARY ==========")
    print(f"Total Income  : {total_income}")
    print(f"Total Expense : {total_expense}")
    print(f"Balance       : {balance}")

    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\nExpense by Category:")
    category_summary = {}

    for exp in expenses:
        cat = exp["category"]
        category_summary[cat] = category_summary.get(cat, 0) + exp["amount"]

    for cat, amt in category_summary.items():
        print(f"{cat}: {amt}")

def main():
    while True:
        print("\n---- Smart Expense Tracker ----")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            view_summary()

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
