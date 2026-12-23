import csv

with open("products_D13.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"{row['product']} costs {row['price']}")