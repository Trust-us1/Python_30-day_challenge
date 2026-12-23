"""
Day 12 - Challenge 2: Daily Sales Summary

Scenario:
The shop's till writes each sale amount to sales.txt, one per line.
At closing time, read the file, work out the total, and save a
one-line summary to summary.txt for the manager.

Input (sales.txt):
500
1200
800
1500

Expected terminal output:
Lines read: 4
Total sales: 4000

Expected summary.txt:
Total sales: 4000
"""

with open("sales.txt", "w") as f:
    f.write("1000\n")
    f.write("2000\n")
    f.write("3000\n")
    
with open("sales.txt", "a") as f:
    f.write("100000\n")
   
        
with open("sales.txt", "r") as f:
    sales = [int(line.strip()) for line in f]
    
print(f"Lines read: {len(sales)}")
print(f"Total sales: {sum(sales)}")

with open("summary.txt", "w") as f:
    f.write(f"Total sales: {sum(sales)}\n")
    f.write(f"Length of sales: {len(sales)}\n")

