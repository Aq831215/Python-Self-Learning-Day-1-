class BankAccount():
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print(f"存入{amount}元，目前餘額：{self.balance}元")
    def withdraw(self, amount):
        fee = 5
        if self.balance < amount + fee:
            print(f"因餘額不足{amount + fee - self.balance}，故無法提領")
        else:
            self.balance -= amount + fee
            print(f"提領後之餘額為{self.balance}")

money = BankAccount('Alan', 4000)
money.withdraw(6000)