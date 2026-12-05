# Question 8 - Savings Account Extends a Bank Account
# This follows the assignment task:
# - create a parent class BankAccount
# - create a child class SavingsAccount
# - use super() in the child constructor
# - inherit deposit() from the parent
# - add a child-specific add_interest(rate) method

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance):
        super().__init__(owner, balance)

    def add_interest(self, rate):
        interest = self.balance * rate / 100
        self.balance += interest
        print(f"Interest added: {interest}. New balance: {self.balance}")


if __name__ == "__main__":
    account = SavingsAccount("Brian", 1000)
    account.deposit(200)
    account.add_interest(10)
