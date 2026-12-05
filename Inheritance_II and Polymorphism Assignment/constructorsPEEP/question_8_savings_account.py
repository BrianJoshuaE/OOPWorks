# Revision note:
# The parent class stores the basic account information.
# The child class adds the interest feature and still inherits the parent attributes.

class BankAccount:
    # Parent class: common bank account data.
    def __init__(self, account_number, holder_name, balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def display_account(self):
        # Show inherited information.
        print(f"Account Number: {self.account_number}")
        print(f"Holder Name: {self.holder_name}")
        print(f"Balance: ${self.balance:.2f}")


class SavingsAccount(BankAccount):
    # Child class: adds a special interest feature.
    def __init__(self, account_number, holder_name, balance, interest_rate):
        # Use super() so the parent attributes are created before the child adds more.
        super().__init__(account_number, holder_name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        # Calculate and apply interest to the balance.
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest added: ${interest:.2f}")
        print(f"New Balance: ${self.balance:.2f}")


if __name__ == "__main__":
    # Create a savings account and show inheritance in action.
    account = SavingsAccount("0102345678", "Brian", 5000.00, 5)
    account.display_account()
    account.add_interest()
