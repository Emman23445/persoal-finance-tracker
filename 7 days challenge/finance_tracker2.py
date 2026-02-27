import json
from datetime import datetime

DATA_FILE = "finance_data.json"
GOAL = 300000  # Your phone goal

# Load data from file
def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            return data.get("incomes", []), data.get("expenses", [])
    except:
        return [], []

# Save data to file
def save_data(incomes, expenses):
    data = {"incomes": incomes, "expenses": expenses}
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Add income
def add_income(incomes, expenses):
    while True:
        try:
            amount = float(input("Enter income amount: ₦"))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            break
        except:
            print("Invalid input. Enter a number.")

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    incomes.append({"amount": amount, "date": now})
    save_data(incomes, expenses)
    print(f"Income of ₦{amount} added on {now}!\n")

# Add expense
def add_expense(incomes, expenses):
    while True:
        try:
            amount = float(input("Enter expense amount: ₦"))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            break
        except:
            print("Invalid input. Enter a number.")

    category = input("Enter category (Food/Transport/Misc): ").strip()
    if category == "":
        category = "Misc"

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    expenses.append({"amount": amount, "category": category, "date": now})
    save_data(incomes, expenses)
    print(f"Expense of ₦{amount} ({category}) added on {now}!\n")

# Show progress toward goal
def show_progress(savings):
    progress = (savings / GOAL) * 100
    if progress < 0:
        progress = 0
    elif progress > 100:
        progress = 100
    print(f"Progress toward goal: ₦{savings} of ₦{GOAL} ({progress:.1f}%)\n")

# View balance and history
def view_balance(incomes, expenses):
    total_income = sum(i["amount"] for i in incomes)
    total_expense = sum(e["amount"] for e in expenses)
    savings = total_income - total_expense

    print("\n=== Income History ===")
    for i, inc in enumerate(incomes, 1):
        print(f"{i}. ₦{inc['amount']} on {inc['date']}")

    print("\n=== Expense History ===")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. ₦{exp['amount']} ({exp['category']}) on {exp['date']}")

    print("\n=== Summary ===")
    print(f"Total Income: ₦{total_income}")
    print(f"Total Expenses: ₦{total_expense}")
    print(f"Current Savings: ₦{savings}")
    show_progress(savings)

# Main menu
def main():
    incomes, expenses = load_data()

    while True:
        print("=== Personal Finance Tracker ===")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance & Progress")
        print("4. Exit")

        choice = input("Choose an option: ").strip()
        print()

        if choice == "1":
            add_income(incomes, expenses)
        elif choice == "2":
            add_expense(incomes, expenses)
        elif choice == "3":
            view_balance(incomes, expenses)
        elif choice == "4":
            print("Data saved. Goodbye! 💰")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()