# Practical 38: Encapsulation and abstraction using classes
from abc import ABC, abstractmethod
class Account(ABC):
    def __init__(self, balance):
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    @abstractmethod
    def account_type(self):
        pass
class SavingsAccount(Account):
    def account_type(self):
        return "Savings Account"
account = SavingsAccount(5000)
print("Type:", account.account_type())
print("Balance:", account.get_balance())
