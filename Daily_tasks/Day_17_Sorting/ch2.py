"""
Day 17 - Challenge 2: Driver Leaderboard

Scenario:
A ride-hailing company wants a leaderboard of its drivers, ranked
from the most trips completed to the fewest.

Input:
drivers = [
    {"name": "Musa",  "trips": 12},
    {"name": "Ngozi", "trips": 18},
    {"name": "Tunde", "trips": 9},
    {"name": "Amaka", "trips": 15},
]

Expected output:
Ngozi: 18 trips
Amaka: 15 trips
Musa: 12 trips
Tunde: 9 trips
"""
drivers = [
    {"name": "Musa",  "trips": 12},
    {"name": "Ngozi", "trips": 18},
    {"name": "Tunde", "trips": 9},
    {"name": "Amaka", "trips": 15},
]

for i in sorted(drivers, key=lambda x: x["trips"], reverse=True):
    print(f"{i["name"]}: {i["trips"]} trips")