"""
Day 15 - Challenge 1: Name Formatter

Scenario:
A sign-up system stores names in lowercase. The badge printer needs
each name in capital letters, sent one at a time. Write a generator
that streams the names in uppercase, and loop over it to print them.

Input:
names = ["ada", "bola", "chidi"]

Expected output:
ADA
BOLA
CHIDI
"""

names = ["ada", "bola", "chidi"]

# 1. The generator: produces one uppercase name at a time
def shout_names(name_list):
    for n in name_list:
        yield n.upper()

# 2. Use it: loop over the generator and print
for name in shout_names(names):
    print(name)