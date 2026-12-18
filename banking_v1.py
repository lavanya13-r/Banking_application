Name=input("Enter Name: ").lower()
username=input("Enter username: ").lower()
password=input("Enter Password: ").lower()
cfpassword=input("Enter conform password: ").lower()
if password==cfpassword:
    bal=int(input("Enter intial balance: "))
    print("Account created successfully!")
else:
    print("give correct password")
uname=input("Enter user name: ")
pword=input("Enter user password: ")
if uname==username and pword==password:
    while True:
        print('''==== Welcome to Lavanya Bank ====
                1.Withdraw Amount
                2.Deposit
                3.check Acount balance
                4.Log out''')
        choice=int(input("Enter your choice: "))
        match choice:
            case 1:
                wamount=int(input("Enter your with draw amount: "))
                if bal>=wamount:
                    bal-=wamount
                    print("with draw amount successfully....")
                else:
                    print("Balance amount is not sufficient")
            case 2:
                damount=int(input("Enter your deposit amount: "))
                if damount>0:
                    bal+=damount
                    print("Deposit amount successfully")
                else:
                    print("please deposit amount more than 0 rupees..")
            case 3:
                print(f"Your account balance is {bal}") 
            case 4:
                print("Thank you for wisiting Lavanya bank!")   
                break    