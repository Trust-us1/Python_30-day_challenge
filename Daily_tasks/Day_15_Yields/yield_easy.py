"""
Day 15 - Challenge 2: Big Order Stream

Scenario:
A shop's order system streams order amounts all day. The sales team
only wants to hear about big orders (1000 or more). Write a generator
that passes through only the big orders, then print each one and the
total number of big orders.

Input:
amounts = [500, 1500, 800, 2000, 1200]

Expected output:
Big order: 1500
Big order: 2000
Big order: 1200
Total big orders: 3
"""

amounts = [500, 1500, 800, 2000, 1200]

# 1. The generator: passes through only the big orders
def big_orders(order_list):
    for a in order_list:
        if a >= 1000:
            yield a

# 2. Use it: print each one and count them (no list needed)
count = 0
for order in big_orders(amounts):
    print(f"Big order: {order}")
    count += 1

print(f"Total big orders: {count}")