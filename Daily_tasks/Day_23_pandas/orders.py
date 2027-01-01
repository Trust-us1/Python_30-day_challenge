import pandas as pd

df = pd.read_csv("orders.csv")
totals = df.groupby("product")["amount"].sum()

print(totals)