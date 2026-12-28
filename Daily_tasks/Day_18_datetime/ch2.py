"""
Day 18 - Challenge 2: Delivery Time Tracker

Scenario:
A logistics company wants to know how many days each order took to
arrive, from the order date to the delivery date.

Input:
orders = [
    {"id": "ORD1", "ordered": "2026-12-01", "delivered": "2026-12-04"},
    {"id": "ORD2", "ordered": "2026-12-10", "delivered": "2026-12-12"},
    {"id": "ORD3", "ordered": "2026-12-20", "delivered": "2026-12-27"},
]

Expected output:
ORD1: delivered in 3 days
ORD2: delivered in 2 days
ORD3: delivered in 7 days
"""

from datetime import datetime

orders = [
    {"id": "ORD1", "ordered": "2026-12-01", "delivered": "2026-12-04"},
    {"id": "ORD2", "ordered": "2026-12-10", "delivered": "2026-12-12"},
    {"id": "ORD3", "ordered": "2026-12-20", "delivered": "2026-12-27"},
]

for order in orders:
    sent = datetime.strptime(order["ordered"], "%Y-%m-%d")
    arrived = datetime.strptime(order["delivered"], "%Y-%m-%d")
    day = (arrived - sent).days
    print(f"{order["id"]}: delivered in {day} days")