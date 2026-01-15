class BankAccount:
    def __init__(self, account_holder):
        self.__balance = 0
        self.__account_holder = account_holder

    def deposit(self, amount):
        self.__validate_amount(amount)

        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        self.__balance -= amount
        
        self.__validate_amount(self.__balance)

        if self.__balance == True:
            print("ERROR: INSUFFICIENT FUNDS.")
            self.__balance += amount
        else:
            pass

        return self.__balance

    def get_balance(self):
        return self.__balance
    
    def get_account_holder(self):
        return self.__account_holder

    def __validate_amount(self, amount):
        if amount > 0:
            return True
        else:
            return False


# chase = BankAccount("Chase")

# print(chase.__balance)


account = BankAccount("Alice")
print(account.get_balance())  # 0

account.deposit(100)
print(account.get_balance())  # 100

account.withdraw(30)
print(account.get_balance())  # 70

account.withdraw(100)  # Should print error (insufficient funds)
print(account.get_balance())  # Still 70

print(account.get_account_holder())

# # This should cause an error:
# print(account.__balance)  # Can't access private property!