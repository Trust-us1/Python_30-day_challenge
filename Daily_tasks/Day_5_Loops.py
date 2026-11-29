""" Goal: Create Daily_tasks/Day_5_For_Loops.py in VS Code. 
Process raw_amounts so that only valid positive transactions (greater than 0) 
are stored as numeric values in a new list called valid_transactions.
When you run your script, it should print the list of valid transactions, 
how many valid transactions were found, and the total valid revenue:"""

raw_amounts = [
    "  250.50  ",
    "-40.00",
    "  0.00 ",
    " 1200.00",
    "75.25  ",
    "  -15.00  "
]

valid_transactions = []
total_valid_revenue = 0

for r in raw_amounts:
    r = float(r.strip())
    if r > 0:
        valid_transactions.append(r)
        total_valid_revenue += r
print(f"Valid Transactions are:{valid_transactions}")
print(f"Total Valid Count: {len(valid_transactions)}")
print(f"Total Valid Revenue:{total_valid_revenue}") 

""" Your overnight ingestion job logged a batch of raw table load results as a list of lists. 
Each inner list represents one table load in the format [table_name, status, rows_loaded].
You need to audit the batch and isolate only the loads 
that have a status of "success" and loaded at least 100 rows. 
Goal
Create Daily_tasks/Day_5_Bonus_List_Of_Lists.py in VS Code. Loop through load_logs so that:
Every qualifying table name is cleaned (lowercase, no extra spaces) 
and added to a list called valid_tables.
You track the total number of rows loaded across all qualifying tables.
Your script prints the list of qualifying tables, how many tables qualified,
and the total rows loaded."""

load_logs = [
    ["  ORDERS  ", "  SUCCESS ", "1500"],
    ["customers ", "failed", "420"],
    ["  inventory ", "Success  ", "85"],
    ["  SHIPMENTS  ", "SUCCESS", "320"],
    ["returns", "  success ", "100"]
]

valid_tables = []
total_rows_loaded = 0

for l in load_logs:
    
    table_loaded = l[0].strip().lower()
    status = l[1].strip().lower()
    rows_loaded = int(l[2])

    if status == "success" and rows_loaded >= 100:
        valid_tables.append(table_loaded)
        total_rows_loaded += rows_loaded
        
print(f"Valid tables: {valid_tables}")
print(f"Total Valid tables: {len(valid_tables)}")
print(f"Total rows loaded: {total_rows_loaded}")
