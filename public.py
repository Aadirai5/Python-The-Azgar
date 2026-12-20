class BankAccount:
    def __init__(self, balance):
        self.balance = balance

account = BankAccount(10000)
print(account.balance)

account.balance = -5000
print(account.balance)

#Problem: Anyone can change the balance directly.


class Atm:
    def __init__(self, amount):
        self.amount = amount

balance = Atm(100000)
print(balance.amount)

balance.amount = +50000
print(balance.amount)
