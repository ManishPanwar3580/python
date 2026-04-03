import pandas as pd

# Replace 'data.csv' with your actual file name
df = pd.read_csv(r"data.csv")

print("First 5 rows:")
print(df.head())

print("\nShape of data (rows, columns):")
print(df.shape)

print("\nColumn names:")
print(df.columns)