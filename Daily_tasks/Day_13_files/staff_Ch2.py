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