class Player:
    def __init__(self, name, health=100):
        self.name = name           # public
        self.health = health       # public
        self._lives = 3            # protected
        self.__score = 0           # "private"

# Name Mangling – How Python “Hides” Private Attributes
# When you use __attribute, Python rewrites it to _ClassName__attribute

# Encapsulation = Bundling data (attributes) and methods that operate on the data inside one unit (the class), while restricting direct access to some of the object’s components.

# Abstraction = Hiding complex implementation details and showing only the necessary parts of an object.


# Example of Encapsulation and Abstraction in Python using Bank Account
class BankAccount:
    def __init__(self, account_number, initial_balance=0):
        self.__account_number = account_number  # Private attribute
        self.__balance = initial_balance        # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ${amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew: ${amount}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number
# Usage
account = BankAccount("123456789", 1000)
account.deposit(500)
account.withdraw(200)
print(f"Account Number: {account.get_account_number()}")
print(f"Current Balance: ${account.get_balance()}")
# Trying to access private attributes directly will raise an AttributeError
# print(account.__balance)  # Uncommenting this line will cause an error
# The user interacts with the BankAccount class through its public methods (deposit, withdraw, get_balance),
# while the internal details (like __balance and __account_number) are hidden from direct access. This demonstrates both encapsulation and abstraction.