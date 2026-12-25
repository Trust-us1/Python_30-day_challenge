"""
Day 16 - Challenge 1: Office Snack Vote

Scenario:
The office ran a poll to choose the snack for the end-of-year party.
Count the votes for each snack and announce the winner.

Input:
votes = ["suya", "puff-puff", "suya", "chin chin", "suya", "puff-puff"]

Expected output:
Votes: Counter({'suya': 3, 'puff-puff': 2, 'chin chin': 1})
Most popular: suya
"""

from collections import defaultdict

counts = defaultdict(int)
for f in ["suya", "puff-puff", "suya", "chin chin", "suya", "puff-puff"]:
    counts[f] += 1

print(dict(counts))