class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance

    # Method overloading using default parameters
    def deposit(self, amount, description=""):
        if amount > 0:
            self.__balance += amount
            if description:
                print(f"Deposited: ${amount} - {description}")
            else:
                print(f"Deposited: ${amount}")
        else:
            print("Deposit amount must be positive.")

    # Method overloading using *args
    def withdraw(self, *amounts):
        total_withdraw = sum(amounts)
        if 0 < total_withdraw <= self.__balance:
            self.__balance -= total_withdraw
            if len(amounts) > 1:
                print(f"Withdrew multiple amounts totaling: ${total_withdraw}")
            else:
                print(f"Withdrew: ${total_withdraw}")
        else:
            print("Invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance


print("=== Bank Account with Method Overloading ===")
account = BankAccount(1000)

# Using overloaded deposit method
account.deposit(500)  # Basic deposit
account.deposit(300, "Birthday gift")  # Deposit with description

# Using overloaded withdraw method
account.withdraw(200)  # Single withdrawal
account.withdraw(50, 25, 75)  # Multiple withdrawals at once

print(f"Final Balance: ${account.get_balance()}")