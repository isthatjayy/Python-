from itertools import count


class Bank:
    def __init__(self,amount):
        self.amount = amount
    def getbalance(self):
        print("current balance is ",self.amount)
    def getdeposit(self,amount):
        self.amount = self.amount + amount
    def withdraw(self,amount):
        self.amount = self.amount - amount

myobj = Bank(1000)
myobj.getbalance()
myobj.getdeposit(500)
myobj.getbalance()