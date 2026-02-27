import json
from datetime import datetime
data_file = "finace_data.json"
goal = 30000000


def load_data():
    try:
        with open(data_file, "r") as file:
            data = json.load(file)
            return data["incomes"], data["expenses"]
    except:
        return[],[]

def save_data(incomes,expenses):
    data = {
        "incomes":incomes,
        "expenses":expenses
    }
    with open(data_file,"w") as file:
        json.dump(data, file , indent=4)


def add_income(incomes, expenses):
    while True:
      try:
        amount = float(input("enter an amount: "))
        if amount <= 0:
            print ("amount should be psitive")
            continue
        break
      except:
        print("invalid input.")
    

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    incomes.append({"ammount":amount , "date":now})
    save_data(incomes,expenses)
    print(f"income of {amount} was added on{now}\n")


def add_expense(incomes , expenses):
    while True:
     try:
        amount = float(input("enter an amount: "))
        if amount <= 0:
           print ("amount should be psitive")
           continue
        break
     except:
        print("invalid input")

    category = input("Enter category(food/ transport / misc ): ").strip()
    if category=="":
        category = "misc"

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    expenses.append({"ammount":amount , "category":category,"date":now})
    save_data(incomes,expenses)
    print(f"exoense of {amount} was remove for {category} on {now}\n")


def show_progress(savings):
    progress = (savings/ goal)*100
    if prgress < 0:
        progress = 0
    elif progress > 100:
        progress = 100
    print(f"progress toward goal :{savings} of {goal} ({progress:.1f}% \n)")


    




def view_balance(incomes,expenses):
    total_income = sum(i["ammount"] for i in incomes)
    total_expense = sum(e["ammount"] for i in expenses)
    savings = total_income - total_expense

    print("/n==== income history")
    for i , inc in enumerate(incomes , 1):
      print(f"{i}. {inc['ammount']} on {inc['date']}")

    print("/n==== expense history===")
    for e , exp in enumerate(expenses , 1):
        print(f"{e}. {exp['ammount']} on ({exp['on category']}) on {exp['date']}")

    print("/n==== summary===")

    print(f"total income {total_income} ")
    print(f"total expense {total_expense} ")
    print(f"your savings is {savings} \n")
    show_progress(savings)

def main_menu():
    incomes , expenses = load_data()
    while True:
        print("---- personal finace tracker----")
        print("1. Add income")
        print("2. Add expense")
        print("3. view balance")
        print("4. EXIT")

        chioce = input("choose an option: ").strip()
        print()

        if chioce == "1":
            add_income(incomes,expenses)
        elif chioce== "2":
            add_expense(incomes,expenses)
        elif chioce == "3":
            view_balance(incomes,expenses)
        elif chioce =="4":
            print("goodbye")
            break
        else:
            print("invalid shit")
    
if __name__ == "__main__":
    main_menu()
        


   