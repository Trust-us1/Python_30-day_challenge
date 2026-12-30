"""
Day 19 - Challenge 1: Product Blueprint

Scenario:
An inventory system needs a Product class. Each product has a name and
a price, and can describe itself. Create two products and have each
one describe itself.

Products:
rice, 45000
beans, 30000

Expected output:
rice costs 45000
beans costs 30000
"""
class product:
    def __init__(self, name, cost):
        self.name = name
        self.cost = cost
     
    def inventory(self):
        print(f"{self.name} costs {self.cost}")
        
a = product("rice", 45000)
b = product("beans", 30000)

a.inventory()
b.inventory()  
