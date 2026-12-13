class BankAccount:
    def __init__(self,owner,balance=0): self.owner=owner; self.balance=balance
    def deposit(self,amount):
        if amount<=0: raise ValueError("Deposit must be positive")
        self.balance+=amount
    def show_balance(self): return f"{self.owner}: {self.balance:.2f}"
