class Bank:
    def __init__(self, name: str, balance: float):
        #private attributes
        self.__name = name
        self.__balance = balance

    def get_balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance is {self.__balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount: float) -> None:
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance is {self.__balance}.")
        else:
            print("Invalid withdrawal amount.")

# Example usage
account = Bank("John Doe", 1000.0)
account.deposit(500.0)
account.withdraw(200.0)
print(f"Final balance for {account._Bank__name}: {account.get_balance()}")

