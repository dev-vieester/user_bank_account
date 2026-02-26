from  bank_accounts import *

victor = BankAccount(1000, 'Victor')
jane = BankAccount(1000, 'Jane')
ivy = InterestRewardsAccount(1000, "Ivy")

victor.withdraw(10)
victor.deposit(2000)
victor.transfer(1500, jane)
ivy.deposit(2000)

