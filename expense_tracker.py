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

def convert_to_csv():
    json_path_1 = os.path.join("My_Finance", "spendings.json")
    csv_path_1 = os.path.join("My_Finance", "spendings.csv")
    json_path_2 = os.path.join("My_Finance", "received.json")
    csv_path_2 = os.path.join("My-Finance", "received.csv")

    if not os.path.exists(json_path_1) or os.path.getsize(json_path_1) == 0:
        print("No expense data available!")
        return

    with open(json_path_1, "r") as jf1:
        expense_data = json.load(jf1)

    eheaders = expense_data[0].keys()

    if not os.path.exists(csv_path_1):
        with open(csv_path_1, "w", newline="") as cf1:
            write = csv.DictWriter(cf1, fieldname = eheaders)
            write.writeheader()
            write.writerows(expense_data)
        print("Created a csv file for expense record.", csv_path_1)

    else:
        with open(csv_path_1, "a", newline="") as cf1:
            write = csv.DictWriter(cf1, fieldnames= eheaders)
            write.writerows(expense_data)  
    print("Appended data to existing CSV:", csv_path_1)    

    if not os.path.exists(json_path_2) or os.path.getsize(json_path_2) == 0:
        print("No income data available!")
        return

    with open(json_path_2, "r") as jf2:
            income_data = json.load(jf2)

    iheaders = income_data[0].keys()

    if not os.path.exists(csv_path_2):
            with open(csv_path_2, "w", newline="") as cf2:
                writer = csv.DictWriter(cf2, fieldname = iheaders)
                writer.writeheader()
                writer.writerows(income_data)
            print("Created a csv file for expense record.", csv_path_2)
    
    else:
            with open(csv_path_2, "a", newline="") as cf2:
                writer = csv.DictWriter(cf2, fieldnames= eheaders)
                writer.writerows(income_data)  
    print("Appended data to existing CSV:", csv_path_2)    

while True:
    print("\nExpense Tracker")
    print("1. Add a spent amount")
    print("2. View amount spent")
    print("3. Add a recieved amount")
    print("4. View a recieved amount")
    print("5. Exit")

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
        print("Thank You for using the Expense Tracker.")
    else:
        print("Invalid option.")


