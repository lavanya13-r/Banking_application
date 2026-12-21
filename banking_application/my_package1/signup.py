
import csv

def sign_up():
    name = input("Enter your name: ")
    user_name = input("Enter your username: ")
    password = input("Enter your password: ")
    cpassword = input("Confirm your password: ")

    # Check whether username already exists
    with open("my_package1/users.csv", "r", newline="") as f:
        reader = csv.reader(f)

        for row in reader:
            if row[1] == user_name:
                print("Username already exists! Please choose another username.")
                return

    if password == cpassword:
        bal = int(input("Enter your initial balance: "))

        with open("my_package1/users.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, user_name, password])

        with open("my_package1/customers/" + user_name + ".csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Username", "Password", "Balance"])
            writer.writerow([name, user_name, password, bal])

        print("Signup successful!")

    else:
        print("Password didn't match!")
