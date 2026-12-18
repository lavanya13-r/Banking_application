from my_package1.data import customers
import csv
def sign_up():
    name=input("enter your name: ")
    user_name=input("enter your user name: ")
    password=input("enter your password: ")
    cpassword=input("conform your password: ")
    if password==cpassword:
            bal=int(input("enter your intial password: "))
            with open("my_package1/users.csv", "a", newline="") as f:
                writer=csv.writer(f)
                writer.writerow([name,user_name,password])

            with open("my_package1/customers/"+user_name+".csv","w",newline="") as f:
                writer=csv.writer(f)
                writer.writerow(["Name","Username","Password","Balance"])
                writer.writerow([name,user_name,password,bal])
            print("Signup successful!")
    else:
        print("password didn\'t match")