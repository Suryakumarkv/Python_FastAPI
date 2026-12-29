class BankAccount:

    def __init__(self, balance):
          self.__balance = balance

    def deposite(self, amount):
        if(amount > 0):
            self.__balance += amount
            print(f"Amount deposited to bank account:  {amount}")
        else:
             print("invalid amount")

    def withdraw(self, amount):
         if(amount > self.__balance):
              print("Invalid balance")
         elif amount <= 0:
              print("Enter the amount greater than 0")
         else:
              self.__balance -= amount
              print(f"amount withdrawl successfull: {amount}")

    def getBalance(self):
         return self.__balance


account = BankAccount(10000)
account.deposite(534)
print(account.getBalance())
account.withdraw(225)

print(account.getBalance())
                   