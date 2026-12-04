import json
import datetime
import os
import csv
import sys

expenses = []
incomes = []
folder_name = "My_Finance"
file_1 = "spendings.json"
file_2 = "recieved.json"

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


def load_data():
    try:
        with open("spendings.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        pass

    try:
        with open("recieved.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        pass

load_data()


def export_unified_csv():
  json_path_1 = os.path.join("My_Finance", "spendings.json")
  json_path_2 = os.path.join("My_Finance", "Recieved.json")
  csv_path = os.path.join("My_Finance", "finance_report.csv")

  combined_records = []

  if os.path.exists(json_path_1) and os.path.getsize(json_path_1) > 0:
    with open(json_path_1, "r") as jf1:
      for item in json.load(jf1):
        combined_records.append({
            "type": "Expense",
            "name": item["name"],
            "date": item["date"],
            "amount": item["expense"],  
        })

  if os.path.exists(json_path_2) and os.path.getsize(json_path_2) > 0:
    with open(json_path_2, "r") as jf2:
      for item in json.load(jf2):
        combined_records.append({
            "type": "Income",
            "name": item["name"],
            "date": item["date"],
            "amount": item["income"],  
        })

  if not combined_records:
    print("No expense or income records available to export.")
    return

  headers = ["type", "name", "date", "amount"]
  with open(csv_path, "w", newline="") as cf:
    writer = csv.DictWriter(cf, fieldnames=headers)
    writer.writeheader()
    writer.writerows(combined_records)

  print("Unified report exported successfully to:", csv_path)


while True:
    print("\nExpense Tracker")
    print("1. Add a spent amount")
    print("2. View amount spent")
    print("3. Add a recieved amount")
    print("4. View a recieved amount")
    print("5. View the finance in a csv file")
    print("6. Exit.")

    options = input("Enter your option: ")

    if options == "1":
        add_expenses()
    elif options == "2":
        show_expenses()
    elif options == "3":
        add_incomes()
    elif options == "4":
        show_incomes()
    elif options == "5":
        export_unified_csv()
    elif options == "6":
        print("Thank You for using FinLedger")
        break
    else:
        print("Invalid option.")


