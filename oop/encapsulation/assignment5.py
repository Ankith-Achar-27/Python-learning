### Assignment 5: Encapsulation with Private Attributes

# Create a class named `BankAccount` with private attributes `account_number` and `balance`.
# Add methods to deposit and withdraw money, and to check the balance.
# Ensure that the balance cannot be accessed directly.


class BankAccount:
    def __init__(self, account_no, account_name, balance):
        self.__account_no = account_no
        self.account_name = account_name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return "Enter a valid amount"

        self.__balance += amount
        return f"{self.account_name} Balance: {self.__balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Enter a valid amount"

        if amount > self.__balance:
            return f"{self.account_name}: Insufficient funds"

        self.__balance -= amount
        return f"{self.account_name} Balance: {self.__balance}"

    def print_balance(self):
        print(f"{self.account_name} Balance: {self.__balance}")


cust1 = BankAccount(1000, "Cust1", 100)
cust2 = BankAccount(1001, "Cust2", 200)
cust3 = BankAccount(1002, "Cust3", 300)

print(cust1.deposit(100))
print(cust2.deposit(200))
print(cust1.withdraw(10))
cust1.print_balance()

# Cust1 Balance: 200
# Cust2 Balance: 400
# Cust1 Balance: 190
# Cust1 Balance: 190