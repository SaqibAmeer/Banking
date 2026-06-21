from database import connect
from security import encrypt_password
class Bank:
    def create_account(self,name,password):

        db = connect()
        cursor = db.cursor()
        password = encrypt_password(password)
        cursor.execute(
        "INSERT INTO users(name,password,balance) VALUES(?,?,?)",
        (name,password,0)
        )
        db.commit()
        db.close()
        print("Account created successfully")



    def login(self,name,password):

        db = connect()
        cursor = db.cursor()
        password = encrypt_password(password)
        cursor.execute(
        "SELECT * FROM users WHERE name=? AND password=?",
        (name,password)
        )
        user = cursor.fetchone()
        db.close()
        return user



    def deposit(self,user_id,amount):

        db = connect()
        cursor = db.cursor()
        cursor.execute(
        "UPDATE users SET balance=balance+? WHERE id=?",
        (amount,user_id)
        )
        cursor.execute(
        "INSERT INTO transactions(user_id,type,amount) VALUES(?,?,?)",
        (user_id,"Deposit",amount)
        )
        db.commit()
        db.close()
        print("Deposit successful")



    def withdraw(self,user_id,amount):

        db = connect()
        cursor = db.cursor()
        cursor.execute(
        "SELECT balance FROM users WHERE id=?",
        (user_id,)
        )
        balance = cursor.fetchone()[0]


        if balance >= amount:

            cursor.execute(
            "UPDATE users SET balance=balance-? WHERE id=?",
            (amount,user_id)
            )
            cursor.execute(
            "INSERT INTO transactions(user_id,type,amount) VALUES(?,?,?)",
            (user_id,"Withdraw",amount)
            )
            db.commit()
            print("Withdraw successful")
        else:
            print("Not enough balance")
        db.close()

    def history(self,user_id):

        db = connect()
        cursor = db.cursor()
        cursor.execute(
        "SELECT type,amount FROM transactions WHERE user_id=?",
        (user_id,)
        )
        data = cursor.fetchall()


        for item in data:
            print(item)
        db.close()