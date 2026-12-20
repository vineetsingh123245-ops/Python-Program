# Name: Vineet Singh | Roll No: 11605 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0          # percent

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = opening_balance           # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- read-only access ----
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount):
        self.history.append((datetime.now().strftime("%d-%m-%Y %H:%M:%S"), kind, amount, self.__balance))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:                 # overdraft protection
            raise ValueError("Insufficient funds (overdraft not allowed).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = (self.history[-1][0], f"TRANSFER->{other.account_number}", amount, self.__balance)

    def show_history(self):
        for t, kind, amt, bal in self.history:
            print(f"  {t} | {kind:<18} | {amt:>10.2f} | Bal: {bal:>10.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return number.isdigit() and len(number) == 6

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<12} Balance: {self.__balance:.2f}"


accounts = {}


def get_account(prompt="Account number: "):
    num = input(prompt).strip()
    if num not in accounts:
        print("Account not found.")
        return None
    return accounts[num]


while True:
    print("\n===== BANK MENU =====")
    print("1.Create  2.Deposit  3.Withdraw  4.Transfer  5.Statement")
    print("6.List accounts  7.Change interest rate  0.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "0":
            break
        elif ch == "1":
            num = input("New 6-digit account number: ").strip()
            if not BankAccount.is_valid_account_number(num):
                print("Invalid account number (must be 6 digits).")
            elif num in accounts:
                print("Account already exists.")
            else:
                name = input("Holder name: ")
                opening = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, opening)
                print("Account created.")
        elif ch in {"2", "3", "4", "5"}:
            acc = get_account()
            if acc is None:
                continue
            if ch == "2":
                acc.deposit(float(input("Amount: ")))
                print("Deposited. ", acc)
            elif ch == "3":
                acc.withdraw(float(input("Amount: ")))
                print("Withdrawn. ", acc)
            elif ch == "4":
                other = get_account("Destination account: ")
                if other is None or other is acc:
                    print("Invalid destination.")
                    continue
                acc.transfer(other, float(input("Amount: ")))
                print("Transferred.\n ", acc, "\n ", other)
            else:
                print(acc)
                acc.show_history()
        elif ch == "6":
            for a in accounts.values():
                print(a)
            print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
        elif ch == "7":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
            print("Rate updated to", BankAccount.interest_rate)
        else:
            print("Invalid choice.")
    except ValueError as e:
        print("Error:", e)
