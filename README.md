---

# 🏦 Python OOP Banking System

A simple Object-Oriented Banking System built with Python.
This project demonstrates **OOP principles**, **inheritance**, and **custom exception handling** in a real-world banking simulation.

---

## 🚀 Features

* ✅ Create bank accounts with minimum opening balance
* ✅ Deposit money
* ✅ Withdraw money with validation
* ✅ Transfer funds between accounts
* ✅ Custom exception handling for insufficient balance
* ✅ Interest rewards account (5% bonus on deposits)
* ✅ Savings account with withdrawal fee

---

## 🧠 Concepts Demonstrated

* Object-Oriented Programming (OOP)
* Inheritance
* Method overriding
* Custom Exceptions
* Encapsulation
* Polymorphism

---

## 📂 Project Structure

```
BankAccount
│
├── BalanceException (Custom Exception)
├── BankAccount (Base Class)
│     ├── deposit()
│     ├── withdraw()
│     ├── transfer()
│     └── viable_transaction()
│
├── InterestRewardsAccount (inherits BankAccount)
│     └── deposit() → adds 5% interest
│
└── SavingsAccount (inherits InterestRewardsAccount)
      └── withdraw() → adds $5 withdrawal fee
```

---

## 🏗 Class Overview

### 1️⃣ BankAccount

Base class that handles:

* Account creation (minimum $1000 opening deposit)
* Balance checking
* Deposits
* Withdrawals
* Transfers
* Transaction validation

---

### 2️⃣ InterestRewardsAccount

* Inherits from `BankAccount`
* Overrides `deposit()`
* Adds **5% bonus interest** on every deposit

Example:

```
Deposit $100 → Balance increases by $105
```

---

### 3️⃣ SavingsAccount

* Inherits from `InterestRewardsAccount`
* Adds a **$5 withdrawal fee**
* Overrides `withdraw()`

Example:

```
Withdraw $100 → $105 deducted ($100 + $5 fee)
```

---

## ⚠ Custom Exception

```python
class BalanceException(Exception):
    pass
```

Used to prevent withdrawals or transfers when the account balance is insufficient.

---

## 💻 Example Usage

```python
acc1 = BankAccount(2000, "Victor")
acc2 = BankAccount(3000, "John")

acc1.deposit(500)
acc1.withdraw(1000)
acc1.transfer(300, acc2)
```

---

## 📌 Requirements

* Python 3.x
* No external libraries required

---

## 🎯 Purpose of This Project

This project was built to:

* Practice OOP principles
* Understand inheritance deeply
* Learn custom exception handling
* Simulate real-world financial logic

---

## 👨‍💻 Author

**Victor Adeniyi**
Senior Flutter Developer | AI Engineer

---


