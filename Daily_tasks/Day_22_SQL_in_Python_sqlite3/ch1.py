"""
Day 22 - Challenge 1: Product Inventory Table

Scenario:
A small shop wants its products stored in a database instead of a
list. Create a products table, load the three products below into it,
then read every row back out of the database and print it.

Products:
rice, 45000
beans, 30000
garri, 12000

Expected output:
rice: 45000
beans: 30000
garri: 12000
"""

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE products (product TEXT, price INTEGER)")

products = [("rice", 45000), ("beans", 30000), ("garri", 12000)]
cur.executemany("INSERT INTO products VALUES (?, ?)", products)
conn.commit()

cur.execute("SELECT * FROM products")
rows = cur.fetchall()
for product, price in rows:
    print(f"{product}:{price}")