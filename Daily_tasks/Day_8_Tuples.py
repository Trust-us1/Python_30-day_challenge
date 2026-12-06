""" Bite-Sized DE Coding Task: Warehouse Partition Audit
Scenario:
Your data warehouse export returned a list of fixed tuples, where each tuple represents (table_name, region, row_count). Some table names and regions have messy spacing and capitalization, and row counts arrived as strings.

You need to audit the export for West African production partitions: keep only records where the region is "NG" or "GH" and the row count is greater than 0.

Goal:
Create Daily_tasks/Day_8_Tuples.py in VS Code. Process partition_exports using tuple unpacking so that:

For every qualifying record, you store the cleaned (table_name, region) pair—lowercase table name, uppercase region—as a tuple inside a set called active_partitions.

You track the total number of rows across all qualifying records (including multiple batches for the same table and region).

Your script prints the active_partitions set, the count of unique active partitions, and the total qualifying rows."""

partition_exports = [
    ("  orders  ", " ng ", "1200"),
    ("users ", "US", "500"),
    ("  payments ", "GH ", "0"),
    ("  SHIPMENTS ", " gh ", "450"),
    ("orders", "NG", "800"),
    ("returns ", "KE", "300")
]

active_partitions = set()
qualifying_row = 0

for p in partition_exports:
    table_name = p[0].strip().lower()
    region = p[1].strip().upper()
    row_count = int(p[2].strip())

    if region in ("NG","GH") and row_count > 0:
        active_partitions.add((table_name,region))
        qualifying_row += row_count

print(f"Qualifying regions:{active_partitions}")
print(f"Number of qualified tables:{len(active_partitions)}")
print(f"Total number of rows:{qualifying_row}")