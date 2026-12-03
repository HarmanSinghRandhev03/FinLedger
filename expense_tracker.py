import json
import datetime
import os
import sys

expenses = []
incomes = []
folder_name = "My_Finance"
file_1 = "spendings.json"
file_2 = "Recieved.json"

def add_expenses():
    name = input("Enter your name: ")

    try:
        amount = float(input("Enter the amount you spend: "))
    except ValueError:
        print("Amount should be a number.")
        return

    today = datetime.datetime.today()
    clean_time = today.strftime("%d-%m-%y %I-%M-%S %p")
    expense = {
        "name" : name,
        "date" : clean_time,
        "expense" : amount
    }
    expenses.append(expense)

    
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        print("The folder named My_Finance is created.")
    file_path_1 = os.path.join(folder_name, file_1)


    if os.path.exists(file_path_1) and os.path.getsize(file_path_1) > 0:
        with open(file_path_1, "r") as f:
            history = json.load(f)
    else:
        history = []

    history.append(expense)

    with open(file_path_1, "w") as f:
        json.dump(history, f, indent=4)

    print("Expense added successfully!")


def add_incomes():
    name = input("Enter your name: ")
    
    try:
        amount = float(input("Enter the money recieved: "))
    except ValueError:
        print("Recieved amount should be a number.")

    today = datetime.datetime.today()
    clean_time = today.strftime("%d-%m-%y %I-%M-%S %p")
    income = {
        "name" : name,
        "date" : clean_time,
        "income" : amount
    }
    incomes.append(income)
    if not os.path.exists(folder_name):
            os.mkdir(folder_name)
            print("The folder named My_Finance is created.")
    file_path_2 = os.path.join(folder_name, file_2)

    if os.path.exists(file_path_2) and os.path.getsize(file_path_2) > 0:
        with open(file_path_2, "r") as f:
            history = json.load(f)
    else:
        history = []
    
    
    history.append(income)
    
    
    with open(file_path_2, "w") as f:
        json.dump(history, f, indent=4)
    
    print("Income added successfully!")

def show_incomes():
    if len(incomes) == 0:
        print("No income record available. ")
        return
    for income in incomes:
        print(f"Name: {income['name']} | Date: {income['date']} | Income: {income['income']}")
        


def show_expenses():
    if len(expenses) == 0:
        print("No expense record available.")
        return
    for expense in expenses:
        print(f"Name: {expense['name']} | Date: {expense['date']} | Expense: {expense['expense']}")


def load_Expenses():
    try:
        with open("expense_tracker.txt", "r") as file:
            for line in file:
                cleaned_line = line.strip()
                if not cleaned_line:
                    continue  # Skip blank lines safely
                
                # Split elements by a comma
                parts = cleaned_line.split(",")
                
                # Check if the line actually has exactly 3 sections (Name, Date, Amount)
                if len(parts) == 3:
                    name, clean_time, amount = parts
                    try:
                        expense = {
                            "name" : name.strip(),
                            "date" : clean_time,
                            "expense": float(amount.strip())
                        }
                        expenses.append(expense)
                    except ValueError:
                        print(f"Skipping line with invalid amount number: {cleaned_line}")
                else:
                    print(f"Skipping badly formatted line (missing commas): {cleaned_line}")

    except FileNotFoundError:
        pass


# Load previous records right when the program starts
load_Expenses()

while True:
    print("\nExpense Tracker")
    print("1. Add expense")
    print("2. View expense")
    print("3. Exit")

    options = input("Enter your option: ")

    if options == "1":
        add_expenses()
    elif options == "2":
        show_expenses()
    elif options == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid Option.")
