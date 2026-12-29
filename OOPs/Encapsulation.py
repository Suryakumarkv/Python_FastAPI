class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print("Amount deposited")

        else:
            print("Invalid amount")

    def withdraw(self, amount):

        if amount > self.__balance:
            print("Insufficient balance")

        elif amount <= 0:
            print("Invalid amount")

        else:
            self.__balance -= amount
            print("Withdrawal successful")

    def get_balance(self):
        return self.__balance


account = BankAccount(10000)

account.deposit(5000)
account.withdraw(2000)

print(account.get_balance())