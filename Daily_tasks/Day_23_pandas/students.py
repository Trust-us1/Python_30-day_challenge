import pandas as pd

df = pd.read_csv("students.csv")
passed = df[df["score"] >= 70]
print(passed)
