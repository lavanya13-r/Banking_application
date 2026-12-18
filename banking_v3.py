customers=[]
def sign_up():
    name=input("enter your name: ")
    user_name=input("enter your user name: ")
    password=input("enter your password: ")
    cpassword=input("conform your password: ")
    if password==cpassword:
            bal=int(input("enter your intial password: "))
            user={
                'name':user_name,
                'password':password,
                'balence':bal
            }
            customers.append(user)
            print("your sigh up is success!")
    else:
        print("password didn\'t match")

def withdraw(user):
    wamount=int(input("Enter your with draw amount: "))
    if user['balence']>=wamount:
        user['balence']-=wamount
        print("with draw amount successfully....")
    else:
        print("Balance amount is not sufficient")

def deposit(user):
    damount=int(input("Enter your deposit amount: "))
    if damount>0:
        user['balence']+=damount
        print("Deposit amount successfully")
    else:
        print("please deposit amount more than 0 rupees..")

def check_balance(user):
    print("Your account balance is ",user['balence'])

def log_out(user):
    print("Thank you for wisiting Lavanya bank!")   

def sign_in():
    user_name=input("enter user name: ")
    password=input("enter your passsword: ")
    for user in customers:
        if(user['name']==user_name and user['password']==password):
            while True:
                print('''==== Welcome to Lavanya Bank ====
                            1.Withdraw Amount
                            2.Deposit
                            3.check Acount balance
                            4.Log out''')
                choice=int(input("Enter your choice: "))
                match choice:
                    case 1:
                        withdraw(user)
                    case 2:
                        deposit(user)
                    case 3:
                        check_balance(user)
                    case 4:
                        log_out(user)
                        break
                    case _:
                        print('invalid credentials')

def cust():
    while True:
        print('''++++welcome to lavanya bank+++
            1.sign up
            2.sigh in
            3.exit
        ''')
        choice=int(input("Enter your choice: "))
        match choice:
            case 1:
                sign_up()
            case 2:
                sign_in()
            case 3:
                print("Thank you for visiting bank services")
                break
            case _:
                print("Thank you for visiting lavanya bank")
                print('invalid credentials')

cust()