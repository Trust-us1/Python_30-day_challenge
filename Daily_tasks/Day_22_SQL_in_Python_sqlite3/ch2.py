"""
Day 22 - Challenge 2: Abuja Sales Query

Scenario:
A delivery company keeps its orders in a database. The Abuja branch
manager wants to see Abuja's orders, biggest first, and the total
amount for Abuja. Use SQL to do the filtering, sorting and adding up.

Orders (customer, city, amount):
Ada,   Abuja, 2500
Bola,  Lagos, 4000
Chidi, Abuja, 5000
Dayo,  Kano,  3000
Efe,   Abuja, 1500

Expected output:
Abuja orders:
Chidi 5000
Ada 2500
Efe 1500
Abuja total: 9000
"""

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE Orders (customer TEXT, city TEXT, amount INTEGER)")

orders = [("Ada", "Abuja", 2500), ("Bola", "Lagos", 4000), ("Chidi", "Abuja", 5000),
          ("Dayo", "Kano", 3000), ("Efe", "Abuja", 1500)]
cur.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders)
conn.commit()

cur.execute("SELECT * FROM orders")
rows = cur.fetchall()

abuja_total = 0

print("Abuja orders:")
for customer, city, amount in rows:
    if city == "Abuja":
        print(f"{customer} {amount}")
        abuja_total += amount
print(f"Abuja total:{abuja_total}")