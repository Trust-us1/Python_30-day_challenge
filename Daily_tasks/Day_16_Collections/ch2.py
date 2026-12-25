"""
Day 16 - Challenge 2: Sales by City

Scenario:
A delivery company recorded today's sales. Management wants the total
sales amount for each city, without using if/else checks to set up
the dictionary keys.

Input:
sales = [
    {"city": "Abuja", "amount": 1500},
    {"city": "Lagos", "amount": 2000},
    {"city": "Abuja", "amount": 500},
    {"city": "Kano",  "amount": 1000},
    {"city": "Lagos", "amount": 1500},
]

Expected output:
Sales by city: {'Abuja': 2000, 'Lagos': 3500, 'Kano': 1000}
"""

from collections import defaultdict

sales = [
    {"city": "Abuja", "amount": 1500},
    {"city": "Lagos", "amount": 2000},
    {"city": "Abuja", "amount": 500},
    {"city": "Kano",  "amount": 1000},
    {"city": "Lagos", "amount": 1500},
]

# Every new city starts at 0 automatically
sales_by_city = defaultdict(int)

for s in sales:
    sales_by_city[s["city"]] += s["amount"]

print(f"Sales by city: {dict(sales_by_city)}")