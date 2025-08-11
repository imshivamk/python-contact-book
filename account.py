
class Account:
    num = 1000
    def __init__(self, name, password, balance):
        self.name = name
        self.password = password
        self.balance = balance
        self.acc_number = num +1
        num += 1
    
    def __str__(self):
        return f"Name: {self.name}, password: {self.password}, balance:{self.balance}"

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
            return
        self.balance -= amount
        print(f"withdew {amount} successfully") 

    def check_balance(self)

