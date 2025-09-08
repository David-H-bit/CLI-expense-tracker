from datetime import datetime
import time
import json

class Expense:
    def __init__(self, name, amount, notes = "", date = None):
        self.name = name
        self.amount = float(amount)
        self.notes = notes
        self.date = datetime.now()
        
    def __repr__(self):
        return f"- {self.name}: ${self.amount:.2f} ({self.date.strftime('%Y-%m-%d')}) \nNote: {self.notes}"
    
    def to_dict(self):
        return {
            "name": self.name,
            "amount": self.amount,
            "notes": self.notes,
            "date": self.date.strftime("%Y-%m-%d %H:%M:%S")
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["amount"],
            data["notes"],
            datetime.strptime(data["date"], "%Y-%m-%d %H:%M:%S")
        )

def save(expenses, filename = "expenses.json"):
    with open(filename, "w") as file:
        json.dump([exp.to_dict() for exp in expenses], file, indent=4)

def load(filename = "expenses.json"):
    try:
        with open (filename, "r") as file:
            data = json.load(file)
            return [Expense.from_dict(item) for item in data]
    except FileNotFoundError:
        return []

def add_expense(expenses):
    expense_name = ""
    expense_amount = -1
    expense_notes = ""

    while expense_name == "" or expense_amount < 0:

        expense_name = input("Please enter the name of your expense: ")
        if expense_name == "":
            print("You have to enter a name for your expense")
            continue

        try:
            expense_amount = float(input("Please enter the amount of your expense: "))
            if expense_amount < 0:
                print("\nYou have to enter an amount for your expense...\n")
                expense_amount = -1
                continue
        except ValueError:
            print("Please enter a valid number")
            expense_amount = -1
            continue

        expense_notes = input("Add a note if you'd like to (if not, just press enter): ")

    expense = Expense(expense_name, expense_amount, expense_notes)
    expenses.append(expense)

    print("The expense has been added\n")

def show_expenses(expenses):
    total = 0
    if expenses == []:
        print("You currently do not have any expenses\n")
        return
    else:
        print("Here are your current expenses\n")
        for exp in expenses:
            print(f"{exp}\n")
            total += exp.amount
        print(f"\nYour total of expenses is {total}\n")

def show_expenses_for_month(expenses):
    if expenses == []:
        print("You currently do not have any expenses")
        return
    else:
        total_month = 0
        month = 0
        while month < 1 or month > 12:
            try:
                month = int(input("Please enter which month you'd like your expenses from (1 is January, 2 is February,...): "))
                if month < 1 or month > 12:
                    print("You can only enter a valid number (between 1 and 12)")
                    month = 0
                    continue
            except ValueError:
                print("Please enter a number")
                month = 0
                continue
            
        for exp in expenses:
            if month == exp.date.month:
                print(f"\n{exp}\n")
                total_month += exp.amount
        print(f"\nYour total for this month is {total_month}\n")

def main():
    print("Expense tracker\n")

    expenses = load()

    while True:
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Show expenses of specific month")
        print("4. Exit")
        print()

        try:
            choice = int(input("Enter what you would like to do (1, 2, 3 or 4): "))
        except ValueError:
            print("Enter a number please")

        match choice:
            case 1:
                print("You chose to add an expense\n")
                add_expense(expenses)
                save(expenses)
            case 2:
                print("You chose to view your expenses\n")
                print()
                show_expenses(expenses)
            case 3:
                print("You chose to view your expenses for a current month\n")
                show_expenses_for_month(expenses)
            case 4:
                print("Exiting, one moment please...\n")
                time.sleep(0.5)
                break
            case _:
                print("You chose a numnber that isn't available...\n")

if __name__ == "__main__":
    main()