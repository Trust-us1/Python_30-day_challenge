"""
Day 19 - Challenge 2: Mobile Wallet

Scenario:
A fintech app needs a Wallet class. Every new wallet belongs to an
owner and starts with a balance of 0. A wallet can take deposits,
allow withdrawals, and show its current balance.

Transactions:
Ada:  deposits 5000, withdraws 1500, deposits 2500
Bola: deposits 1000

After all transactions, show both wallets.

Expected output:
Ada has 6000
Bola has 1000
"""

class Wallet:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0          # every new wallet starts empty

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def show(self):
        print(f"{self.owner} has {self.balance}")


# Build the objects AFTER the class is finished (no indent)
ada = Wallet("Ada")
ada.deposit(5000)
ada.withdraw(1500)
ada.deposit(2500)

bola = Wallet("Bola")
bola.deposit(1000)

ada.show()
bola.show()