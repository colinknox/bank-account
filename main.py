class BankAccount:
    def __init__(self, account_holder):
        self.__balance = 0
        self.__account_holder = account_holder

    def deposit(self, amount):
        result = self.__validate_amount(amount)
        if result == True:
            self.__balance += amount
            return self.__balance
        else:
            print("Error: PLEASE DEPOSIT MORE THAN $0")
    
    def withdraw(self, amount):
        result = self.__validate_amount(amount)
        
        if result == True:
            if 0 < self.__balance >= amount:
                self.__balance -= amount
                return self.__balance
            else:
                print("ERROR: INSUFFICIENT FUNDS TO WITHDRAW.")
        else:
            print("ERROR: PLEASE WITHDRAW MORE THAN $0.")
        
    def get_balance(self):
        return self.__balance
    
    def get_account_holder(self):
        return self.__account_holder

    def __validate_amount(self, amount):
        if amount > 0:
            return True
        else:
            return False