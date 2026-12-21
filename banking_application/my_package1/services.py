import csv

def save_transaction(user_name,operation,amount,balance):
    file="my_package1/customers/"+user_name+".csv"
    with open(file,"a",newline="") as f:
        writer=csv.writer(f)
        writer.writerow([user_name, operation, amount, balance])


def withdraw(user_name):
    file="my_package1/customers/" + user_name + ".csv"
    with open(file, "r") as f:
        rows=list(csv.reader(f))
    balance=int(rows[1][3])
    amount=int(input("Enter withdrawal amount: "))
    if amount<=balance:
        balance=balance-amount
        rows[1][3]=balance
        with open(file,"w",newline="") as f:
            csv.writer(f).writerows(rows)
        save_transaction(user_name,"Withdrawal",amount,balance)
        print("Withdrawal successful!")
    else:
        print("Insufficient balance or invalid amount")

def deposit(user_name):
    file="my_package1/customers/" + user_name + ".csv"
    with open(file, "r") as f:
        rows=list(csv.reader(f))
    balance=int(rows[1][3])
    amount=int(input("Enter deposit amount: "))
    if amount>0:
        balance=balance+amount
        rows[1][3]=balance
        with open(file,"w",newline="") as f:
            csv.writer(f).writerows(rows)
        save_transaction(user_name,"Deposit",amount,balance)
        print("Deposit successful!")
    else:
        print("Enter a valid amount")

def check_balance(user_name):
    file="my_package1/customers/"+user_name+".csv"
    with open(file,"r") as f:
        rows=list(csv.reader(f))
    print("Your account balance is:",rows[1][3])

def log_out(user_name):
    print("Thank you for visiting Lavanya Bank!")
