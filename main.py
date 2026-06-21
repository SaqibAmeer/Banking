from database import create_tables
from bank import Bank

create_tables()
bank = Bank()

while True:
    print("""
1. Create Account
2. Login
3. Exit
""")

    choice=input("Choose: ")

    if choice=="1":
        name=input("Enter name: ")
        password=input("Enter password: ")
        bank.create_account(name,password)
    elif choice=="2":
        name=input("Name: ")
        password=input("Password: ")
        user = bank.login(name,password)
        if user:
            print("Login successful")
            while True:
                print("""
1. Deposit
2. Withdraw
3. Transaction History
4. Logout
""")
                option=input("Choose: ")
                if option=="1":
                    amount=float(input("Amount: "))

                    bank.deposit(
                    user[0],
                    amount
                    )
                elif option=="2":
                    amount=float(input("Amount: "))
                    bank.withdraw(
                    user[0],
                    amount
                    )
                elif option=="3":
                    bank.history(
                    user[0]
                    )
                elif option=="4":
                    break
        else:
            print("Wrong login")
    elif choice=="3":
        break
