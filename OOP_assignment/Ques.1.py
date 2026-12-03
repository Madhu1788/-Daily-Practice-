# Q1. Bank Account (Class and Object)
# Create a BankAccount class with account_no, holder_name and
# balance.
# - Methods: deposit(), withdraw(), check_balance(), __str__().
# - Block negative deposits and overdrafts.
# - Add transfer(other_account, amount).
# - Create 3 accounts, do some transactions and transfers, and print all
#balances.
# class BankAccount:

#     # Constructor: runs automatically when an object is created
#     def __init__(self, account_no, holder_name, balance):
#         self.account_no = account_no
#         self.holder_name = holder_name
#         self.balance = balance

#     # Method to deposit money
#     def deposit(self, amount):
#         if amount <= 0:
#             print("Deposit amount must be positive.")
#         else:
#             self.balance = self.balance + amount
#             print("Money deposited successfully.")

#     # Method to withdraw money
#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Withdrawal amount must be positive.")
#         elif amount > self.balance:
#             print("Insufficient balance.")
#         else:
#             self.balance = self.balance - amount
#             print("Money withdrawn successfully.")

#     # Method to display current balance
#     def check_balance(self):
#         print("Balance:", self.balance)

#     # Method to transfer money to another account
#     def transfer(self, other_account, amount):
#         if amount <= 0:
#             print("Transfer amount must be positive.")
#         elif amount > self.balance:
#             print("Insufficient balance for transfer.")
#         else:
#             self.balance = self.balance - amount
#             other_account.balance = other_account.balance + amount
#             print("Transfer successful.")

#     # Special method to display account details
#     def __str__(self):
#         return f"Account: {self.account_no}, Name: {self.holder_name}, Balance: {self.balance}"


# # Creating three account objects
# account1 = BankAccount(101, "Madhu", 5000)
# account2 = BankAccount(102, "Riya", 3000)
# account3 = BankAccount(103, "Aman", 2000)

# # Performing transactions
# account1.deposit(1000)
# account2.withdraw(500)
# account1.transfer(account3, 1000)

# # Printing all account details
# print(account1)
# print(account2)
# print(account3)

class BankAccount:

    def __init__(self, account_no, holder_name, balance):
        self.account_no = account_no
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a positive amount.")
        else:
            self.balance += amount
            print("Amount deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a positive amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print("Amount withdrawn successfully.")

    def check_balance(self):
        print("Current Balance:", self.balance)

    def transfer(self, other_account, amount):
        if amount <= 0:
            print("Enter a positive amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            other_account.balance += amount
            print("Transfer successful.")

    def __str__(self):
        return f"{self.account_no} - {self.holder_name} - Balance: {self.balance}"


# Taking details of 3 accounts from user
accounts = []

for i in range(3):
    print("\nEnter Account", i + 1, "Details")

    acc_no = int(input("Enter account number: "))
    name = input("Enter account holder name: ")
    balance = float(input("Enter opening balance: "))

    account = BankAccount(acc_no, name, balance)
    accounts.append(account)


# Select account for transaction
index = int(input("\nEnter account number index (1-3): ")) - 1

if 0 <= index < 3:
    account = accounts[index]

    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Transfer")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount)

    elif choice == 2:
        amount = float(input("Enter withdrawal amount: "))
        account.withdraw(amount)

    elif choice == 3:
        account.check_balance()

    elif choice == 4:
        receiver_index = int(input("Enter receiver account index (1-3): ")) - 1
        amount = float(input("Enter transfer amount: "))

        if 0 <= receiver_index < 3 and receiver_index != index:
            account.transfer(accounts[receiver_index], amount)
        else:
            print("Invalid receiver account.")

    else:
        print("Invalid choice.")

else:
    print("Invalid account index.")

# Display all account balances
print("\n----- ALL ACCOUNTS -----")
for account in accounts:
    print(account)