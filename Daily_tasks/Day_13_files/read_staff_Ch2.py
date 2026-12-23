"""
Day 13 - Challenge 2: Data Team Export

Scenario:
HR shared a staff list. The data manager wants a separate CSV file
containing only the people in the Data department, with the same
columns, so they can upload it to another system.

Input (staff.csv):
name,department
Ada,Data
Bola,Sales
Chidi,Data
Dayo,HR

Expected terminal output:
Wrote 2 rows to data_team.csv

Expected data_team.csv:
name,department
Ada,Data
Chidi,Data
"""

import csv

# Block 1: READ the staff list and keep only the Data department
with open("staff_Ch2.csv", newline="") as f:
    reader = csv.DictReader(f)
    data_team = [row for row in reader if row["department"] == "Data"]

# Block 2: WRITE the Data team to a new file
with open("data_team.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "department"])
    writer.writeheader()
    writer.writerows(data_team)

print(f"Wrote {len(data_team)} rows to data_team.csv")