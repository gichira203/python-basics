class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
        else:
        print("insufficient balance")

        def get_balance(self):
            return self.balance

account=BankAccount("Frank",100)
account.deposit(100)
account.withdraq(500)
print("Balance", account.balance)