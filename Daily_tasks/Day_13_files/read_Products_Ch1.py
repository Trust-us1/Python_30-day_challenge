"""
Day 13 - Challenge 1: Product Price List

Scenario:
A supplier sent a price list as a CSV file. Read it and print
each product with its price.

Input (products.csv):
product,price
rice,45000
beans,30000
garri,12000

Expected output:
rice costs 45000
beans costs 30000
garri costs 12000
"""

import csv

with open("products_D13.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"{row['product']} costs {row['price']}")