class Account:
    def __init__(self, id, holder_name):
        self.id = id 
        self.holder_name = holder_name
        self._balance = 0 #encapsulation

    def check_balance(self):
        print(f"Balance: {self._balance}")
    
    def deposit(self, amount):
        self._balance += amount
        print(f"Deposite successful. Updated balance: {self._balance}")

    def withdraw(self, amount):
        if self._balance >= amount:
            self._balance -= amount
            print(f"withdraw successful. Currant balance: {self._balance}")
        else:
            print("Balance is less then ask")


class SavingsAccount(Account):  #inheritance
    
    def calculate_interest(self):
        INTEREST_RATE = 0.04 #4% INTEREST
        interest = self._balance * INTEREST_RATE
        print(f"interest:{interest}")

class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 1000  #polymorpism
    def withdraw(self, amount):
        if self._balance + self.OVERDRAFT_LIMIT >= amount:
            self._balance -= amount
            print(f"withdraw successful. Currant balance: ", {self._balance})
        else:
            print("Balance ask is over")

class Bank:
    def __init__(self, name, city):
        self.name = name 
        self.city = city 
        self.__accounts= {}

    def create_account(self, id, holder_name, account_type):
        if account_type=="saving":
            new_account = SavingsAccount(id,holder_name )
        elif account_type=="current":
            new_account = CurrentAccount(id,holder_name)
        self.__accounts[id] = new_account
        print("account creation is successful")
        return new_account
    
    def get_account(self, id):
        if id not in self.__accounts:
            print("account not found!")
        else:
            account = self.__accounts[id]
            print(f"\nid: {account.id}\nholder name: {account.holder_name}")
            return account

my_bank = Bank("SBI", "Siddapura")

def display_menu():
    print(" --- Banking system ---")
    print("1. create account")
    print("2. check balance")
    print("3. deposit")
    print("4. withdraw")
    print("5. check interest(saving account only)")
    print("6. exit")

while(True):
    display_menu()
    choice = int(input("enter your choice: "))

    if choice == 6:
        print("Thank for using our banking system")
        break

    if choice in {1, 2, 3, 4, 5}:
        if choice == 1:
            id = int(input("enter your id:- "))
            holder_name = input("enter your name:- ")
            account_type = input("enter your account type:- ")

            account = my_bank.create_account(
                id,
                holder_name,
                account_type
            )

        elif choice == 2:
            id = int(input("enter your id:- "))
            account = my_bank.get_account(id)
            if account:
                account.check_balance()

        elif choice == 3:
            id = int(input("enter your id:- "))
            account = my_bank.get_account(id)
            if account:
                amount = int(input("Enter amount to deposit: "))
                account.deposit(amount)

        elif choice == 4:
            id = int(input("enter your id:- "))
            account = my_bank.get_account(id)
            if account:
                amount = int(input("Enter amount to withdraw: "))
                account.withdraw(amount)

        elif choice == 5:
            id = int(input("enter your id:- "))
            account = my_bank.get_account(id)
            if account:
                if isinstance(account, SavingsAccount):
                    account.calculate_interest()
                else:
                    print("Interest calculate is only available for savinngs account!")
    else:
        print("invalid choice...Try again")