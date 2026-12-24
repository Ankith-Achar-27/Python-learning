### Assignment 13: Encapsulation in Class Hierarchies

# Create a base class named `Account` with private attributes `account_number` and `balance`.
# Add methods to get and set these attributes.
# Create a derived class named `SavingsAccount` that adds an attribute `interest_rate`.
# Create an object of the `SavingsAccount` class and test the encapsulation.

class Account:
    def __init__(self, account_number, balance):
        self.__account_number = account_number
        self.__balance = balance


    def get_account_number(self):
        return self.__account_number

    def get_balance(self):
        return self.__balance


    def set_account_number(self, account_number):
        self.__account_number = account_number

    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Balance cannot be negative")


class SavingsAccount(Account):
    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate



savings = SavingsAccount(1001, 50000, 5.5)


print("Account Number:", savings.get_account_number())
print("Balance:", savings.get_balance())


print("Interest Rate:", savings.interest_rate)


savings.set_balance(60000)
savings.set_account_number(2001)

print("\nAfter updating:")
print("Account Number:", savings.get_account_number())
print("Balance:", savings.get_balance())
