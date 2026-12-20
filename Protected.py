#With Encapsulation (Protected Member)
#A single underscore _ indicates a protected variable.



class BankAccount:
    def __init__(self, balance):
        self._balance = balance

account = BankAccount(10000)

print(account._balance)




#Although Python allows access, _balance means:
#"This variable is intended for internal use.


class Atm:
    def __init__(self, amount):
        self._amount = amount

balence = Atm()