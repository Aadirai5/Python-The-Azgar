#With Encapsulation (Private Member)

#A double underscore __ makes a variable private.

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

account = BankAccount(10000)

print(account.__balance)