from my_package1.sign_in import sign_in
from my_package1.sign_up import sign_up

def cust():
    while True:
        print('''
        ++++ Welcome to Lavanya Bank ++++
        1. Sign up
        2. Sign in
        3. Exit
        ''')
        choice=int(input("Enter your choice: "))
        match choice:
            case 1:
                sign_up()
            case 2:
                sign_in()
            case 3:
                print("Thank you for visiting Lavanya Bank")
                break
            case _:
                print("Invalid choice")
cust()