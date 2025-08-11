from account import Account

class Bank:
    def __init__(self):
        self.accounts = []
    
    def create_account(self, account:Account):
        self.accounts.append(account)

    def view_accounts(self):
        print("account no.\t Name")
        
        for acc in self.accounts:
            print(f"{acc.acc_number}\t {acc.name}")