class Account:
    def __init__(self, name, balance=0):
        self.__account_name = name
        self.__account_balance = balance
        self.set_balance(balance)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount cant zero or less")
        else:
            self.set_balance(self.get_balance() + amount)
            return True

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount cant be zero or less")
        elif amount > self.__account_balance:
            raise ValueError("Value can't exceed account balance")
        else:
            self.set_balance(self.get_balance() - amount)
            return True
        
    def get_balance(self):
        return self.__account_balance
    
    def get_name(self):
        return self.__account_name
    
    def set_balance(self, amount):
        if amount <= 0:
            self.__account_balance = 0
        else:
            self.__account_balance = amount

    def set_name(self, name):
        self.__account_name = name

    def __str__(self):
        return f"Account name = {self.__account_name}, Account balance = {self.__account_balance:.2f}"

class SavingAccount(Account):
    MINIMUM = 100
    RATE = 0.02
    def __init__(self, name):
        super().__init__(name, SavingAccount.MINIMUM)
        self.__deposit_count = 0

    def apply_interest(self):
        self.set_balance(self.get_balance() * (1 + self.RATE))

    def deposit(self, amount):
        if super().deposit(amount):
            self.__deposit_count += 1
            if self.__deposit_count % 5 == 0:
                self.apply_interest()
            return True
        return False
        
    def withdraw(self, amount):
        current_bal = self.get_balance()
        if amount <= 0:
            raise ValueError("Amount cant be zero or less")
        elif (current_bal - amount) < self.MINIMUM:
            raise ValueError(f"Can't go exceed minimum of {self.MINIMUM}")
        else:
            self.set_balance(current_bal - amount)
            return True
        
    def set_balance(self, amount):
        if amount <= self.MINIMUM:
            super().set_balance(self.MINIMUM)
        else:
            super().set_balance(amount)

    def get_count(self):
        return self.__deposit_count
    
    def set_count(self, count):
        self.__deposit_count = count
        
    def __str__(self):
        return f"SAVING ACCOUNT: {super().__str__()}"
    
    