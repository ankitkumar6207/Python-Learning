class BankAccount:
    def __init__(self):
        self.__balance = 1000

    # def deposit(self, amount):
    #     self.balance += amount

    def show_balance(self):
        return self.__balance

acc = BankAccount()
# acc.deposit(500)
print(acc.show_balance())
