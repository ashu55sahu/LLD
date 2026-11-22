from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, balance):
        self.balance= balance

    @abstractmethod
    def deposite(self, amount:int):
        pass
class withdrawable_account(Account):
    def __init__(self,balance):
        super().__init__(balance)
    @abstractmethod
    def withdraw(self,amount):
        pass
class SavingsAccount(withdrawable_account):
    def __init__(self, balance):
        super().__init__(balance)
    def deposite(self, amount):
        self.balance+=amount
        print(f"Deposited {amount}, Current balance: {self.balance}")
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrew {amount}, Current balance: {self.balance}")
        else:
            print("Insufficient funds")
class Fixed_deposite(Account):
    def __init__(self, balance):
        super().__init__(balance)
    def deposite(self, amount:int):
        self.balance+=amount
        print(f"Deposited {amount}, Current balance: {self.balance}")

save= SavingsAccount(1000)
fd = Fixed_deposite(1000)
save.deposite(500)
save.withdraw(100)
fd.deposite(200)