from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass


class SBI_ATM(ATM):

    def withdraw(self, amount):
        print(f"₹{amount} withdrawn successfully")


aadi = SBI_ATM()
aadi.withdraw(5000)