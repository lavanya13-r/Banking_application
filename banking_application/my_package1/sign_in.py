import csv
from my_package1.services import withdraw, deposit, check_balance, log_out

def sign_in():
    user_name=input("Enter user name: ")
    password=input("Enter your password: ")
    file="my_package1/customers/"+user_name+".csv"
    with open(file,"r") as f:
        data=csv.reader(f)
        next(data)
        user=next(data)
    if user[1]==user_name and user[2]==password:
        while True:
            print("""
            ==== Welcome to Lavanya Bank ====
            1. Withdraw Amount
            2. Deposit
            3. Check Account Balance
            4. Log out
            """)
            choice=int(input("Enter your choice: "))
            match choice:
                case 1:
                    withdraw(user_name)
                case 2:
                    deposit(user_name)
                case 3:
                    check_balance(user_name)
                case 4:
                    log_out(user_name)
                    break
                case _:
                    print("Invalid choice")

    else:
        print("Invalid username or password")