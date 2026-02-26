class BalanceException(Exception):
    pass

class BankAccount:
    def __init__(self, initial_deposit, account_name):
        self.account_name = account_name
        if initial_deposit < 1000:
            print(f"Sorry {self.account_name}: \nYou made a deposit of {initial_deposit}\nMinimum amount to open account is $1000.00\n")
            return
        else:
            self.balance = initial_deposit
        print(f"\nAccount '{self.account_name}' balance = ${self.balance:.2f}\n")


    def get_balance(self):
        print(f"\nAccount '{self.account_name}' balance = ${self.balance:.2f}")


    def deposit(self, amount):
        self.balance = self.balance + amount
        print("\nDeposit complete.")
        self.get_balance()

    def viable_transaction(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalanceException(f"\nSorry, account '{self.account_name}' only has a balance of ${self.balance:.2f}")

    def withdraw(self, amount):
        try:
            self.viable_transaction(amount)
            self.balance = self.balance - amount
            print("\nWithdraw complete.")
            self.get_balance()
        except BalanceException as error:
            print(f'\nWithdraw interrupted: {error}')

    def transfer(self, amount, account):
        try:
            print('\n**********\n\nBeginning Transfer.. 🚀')
            self.viable_transaction(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print('\nTransfer complete! ✅\n\n**********')
        except BalanceException as error:
            print(f'\nTransfer interrupted. ❌ {error}')

class InterestRewardsAccount(BankAccount):
    def deposit(self, amount):
        self.balance = self.balance + (amount * 1.05)
        print("\nDeposit complete.")
        self.get_balance()
class SavingsAccount(InterestRewardsAccount):
    def __init__(self, initial_deposit, account_name):
        super().__init__(initial_deposit, account_name)
        self.fee = 5

    def withdraw(self, amount):
        try:
            self.viable_transaction(amount + 5)
            self.balance = self.balance - (amount + 5)
            print("\nWithdraw completed.")
            self.get_balance()
        except BalanceException as error:
            print(f'\nWithdraw interrupted: {error}')

