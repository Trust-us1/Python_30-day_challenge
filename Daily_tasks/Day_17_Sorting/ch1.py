"""
Day 17 - Challenge 1: Price Ranking

Scenario:
A shop owner wants to see today's sale amounts from the highest to
the lowest.

Input:
prices = [2500, 800, 4000, 1200]

Expected output:
Highest to lowest: [4000, 2500, 1200, 800]
"""
prices = [2500, 800, 4000, 1200]
print(f"Highest to lowest: {sorted(prices, reverse=True)}")