# Online Banking System
# Requirements
# 1. Create an abstract class BankAccount
# - Import ABC and abstractmethod.
# - Inherit BankAccount from ABC.
# - Constructor should accept account_holder and balance.
# - account_holder → Public.
# - __balance → Private.
# 2. Create these methods
# - get_balance() – Getter to return the private balance.
# - deposit(amount) – Add money only if amount is positive.
# - withdraw(amount) – Withdraw only if sufficient balance is available.
# - show_details() – Display account holder and balance.
# 3. Create two abstract methods
# - calculate_interest()
# - account_type()
# 4. Create child classes

# SavingsAccount(BankAccount)
# - Interest rate: 6%.
# - Account type: Savings.
# CurrentAccount(BankAccount)
# - Interest rate: 3%.
# - Account type: Current.
# Both child classes must implement the abstract methods.

from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.__balance = balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if amount >=0:
            self.__balance += amount
            print(f"Deposit successful: {amount}")
        else:
            print("Invalid deposit amount!")
            
    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrawal successful: {amount}")
        else:
            print("Insufficient balance!")
            
    def show_details(self):
        print(f"account holder:{self.account_holder}")
        print(f"Account Type: {self.account_type()}")
        print(f"Balance: {self.get_balance()}")
    
    @abstractmethod
    def calculate_interest(self):
        pass
    
    @abstractmethod
    def account_type(self):
        pass

class SavingsAccount(BankAccount):
    def calculate_interest(self):
        return self.get_balance() * 6 / 100
    def account_type(self):
        return "Savings"
         
class CurrentAccount(BankAccount):
    def calculate_interest(self):
        return self.get_balance() * 3 / 100
    def account_type(self):
        return "Current"
    
s = SavingsAccount("Jagdish", 20000)
c = CurrentAccount("Rahul", 50000)
s.show_details()
print()
c.show_details()
print()

s.deposit(5000)
s.withdraw(3000)
c.withdraw(60000)
print()

print("Savings Interest:", s.calculate_interest())
print("Current Interest:", c.calculate_interest())





