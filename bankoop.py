# class BankAccount:
#   def __init__(self, balance):
#     self.__balance = balance

#   def check_balance(self):
#     print("your balance is", self.__balance )

#   def deposit(self, amount):
#     if amount > 0:
#       self.__balance += amount
#     else:
#       print("Unsuccessful")

#   def withdraw(self, amount):
#     if amount > 0:
#       self.__balance -= amount
#     else:
#       print("Unsuccessful")

#   def account_type(self):
#     print("Generic account")

# class SavingsAccount(BankAccount):
#   def account_type(self):
#     print("Savings account")

# class CurrentAccount(BankAccount):
#   def account_type(self):
#     print("Current account")

# user = BankAccount(100)
# user.check_balance()
# user.deposit(1000)
# user.check_balance()
# user.withdraw(500)
# user.check_balance()



    # practise / practice


class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    
    def balance_cheak(self):
        print("Your balance is =",self.__balance)
    
    def deposit(self,amount):
        if amount>0:
           self.__balance+= amount
        else:
            print("Unsuccessful;")

    def withdraw(self,amount):
        if amount>0:
            self.__balance-=amount
        else:
            print("Unsucessful")

class SavingsAccount(BankAccount):
    def account_type(self):
        print("Savings Account")

class CurrentAccount(BankAccount):
    def account_type(self):
        print("Current Account")

user=BankAccount(1000)
user.balance_cheak()
user.deposit(500)
user.balance_cheak()
user.withdraw(250)
user.balance_cheak()
use=SavingsAccount(10000)
use.account_type()
user.balance_cheak()