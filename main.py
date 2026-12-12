class BankAccount:
    def __init__(self, owner: str, account_number: int, balance: int):
        self.owner = owner
        self.__account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("The amount is more than balance")

    def show_balance(self):
        return self.balance


class SavingAccount(BankAccount):
    def __init__(self, owner, account_number, balance, interest_rate: float):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self.balance += self.balance * self.interest_rate


account = BankAccount("arshiya", 131315, 590)
saving_account = SavingAccount("arshiya", 212521, 800, 0.2)

account.deposit(50)
saving_account.deposit(90)

print(account.show_balance())
print(saving_account.show_balance())

account.withdraw(170)
saving_account.withdraw(125)

print(account.show_balance())
print(saving_account.show_balance())

saving_account.add_interest()

print(saving_account.show_balance())

try:
    print(account.__account_number)
except AttributeError:
    print("couldn't find that attribute")
