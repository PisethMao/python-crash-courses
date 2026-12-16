class BankingAccount:
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Deposit amount must be positive.")
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Withdrawal amount must be positive and less than or equal to the current balance.")
    def get_balance(self):
        return self.__balance

account = BankingAccount(1000)
account.deposit(500)
print("Balance after deposit:", account.get_balance())
account.withdraw(200)
print("Balance after withdrawal:", account.get_balance())
account.withdraw(2000) 
print("Balance after attempting to withdraw too much:", account.get_balance())