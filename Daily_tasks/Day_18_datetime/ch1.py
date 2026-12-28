"""
Day 18 - Challenge 1: Date Format Converter

Scenario:
A company's database stores dates as YYYY-MM-DD, but the Nigerian
office's reports need them as DD/MM/YYYY. Convert each date.

Input:
dates = ["2026-12-25", "2027-01-01", "2027-02-14"]

Expected output:
25/12/2026
01/01/2027
14/02/2027
"""

from datetime import datetime

dates = ["2026-12-25", "2027-01-01", "2027-02-14"]

for d in dates:
    converted = datetime.strptime(d, "%Y-%m-%d").strftime("%d/%m/%Y")
    print(converted)
    
"or"
 

dates = ["2026-12-25", "2027-01-01", "2027-02-14"]

for date in dates:
    year, month, day = date.split("-")
    print(f"{day}/{month}/{year}")
