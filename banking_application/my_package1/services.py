import csv

def withdraw(user_name):
    file = "my_package1/customers/" + user_name + ".csv"
    with open(file, "r") as f:
        rows = list(csv.reader(f))

    balance = int(rows[1][3])
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        rows[1][3] = balance - amount
        print("Withdrawal successful!")
    else:
        print("Insufficient balance or invalid amount")

    with open(file, "w", newline="") as f:
        csv.writer(f).writerows(rows)


def deposit(user_name):
    file = "my_package1/customers/" + user_name + ".csv"
    with open(file, "r") as f:
        rows = list(csv.reader(f))

    balance = int(rows[1][3])
    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        rows[1][3] = balance + amount
        print("Deposit successful!")
    else:
        print("Enter a valid amount")

    with open(file, "w", newline="") as f:
        csv.writer(f).writerows(rows)


def check_balance(user_name):
    file = "my_package1/customers/" + user_name + ".csv"
    with open(file, "r") as f:
        rows = list(csv.reader(f))

    print("Your account balance is:", rows[1][3])


def log_out(user_name):
    print("Thank you for visiting Lavanya Bank!")