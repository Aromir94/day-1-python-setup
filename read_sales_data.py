import pandas as pd

df = pd.read_csv("sales_data.csv")

print("First 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns)

print("\nTotal sales:")
print(df["sales"].sum())

print("\nSales by product:")
print(df.groupby("product")["sales"].sum())