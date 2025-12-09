# You can modify class attributes in Python by directly assigning new values to them.
# and this will affect all instances of the class that access that attribute.
# Warning: Changing via an instance creates an instance attribute instead of modifying the class attribute.

class BankAccount:
    bank_name = "Global Bank"
    interest_rate = 0.02
    total_accounts = 0

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1
        print(f"Account created for {self.owner} at {BankAccount.bank_name} with balance ${self.balance}")

    def apply_interest(self):
        self.balance += self.balance * BankAccount.interest_rate
        print(f"{self.owner}'s new balance: ${self.balance:.2f}")

# Setup
acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 5000)

acc1.apply_interest()   # +20 → $1020.00
acc2.apply_interest()   # +100 → $5100.00

# Bank announces rate hike!
print("\nBank raises interest rate to 5%!")
BankAccount.interest_rate = 0.05

# Apply new rate
acc1.apply_interest()   # +51 → ~$1071
acc2.apply_interest()   # +255 → ~$5355

print(f"Total accounts: {BankAccount.total_accounts}")
print(f"New global rate: {BankAccount.interest_rate*100}%")