class BankAccount:
    count = 0
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance
        BankAccount.count += 1


    def deposit(self, amount):
        self.balance += amount

    def get_balance(self):
        return self.balance

    @classmethod
    def get_total_accounts(cls):
        return cls.count

    def withdraw (self, amount):
     if amount <= self.balance:
        self.balance += amount
     else:
         raise ValueError ("Недостаточно средств!")
