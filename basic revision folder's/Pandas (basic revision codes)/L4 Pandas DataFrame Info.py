import pandas as pd

df = pd.DataFrame({
    "name": ["Manish", "Rahul", "Priya"],
    "age": [17, 18, 17],
    "height": [5.8, 5.9, 5.6]
})

print("First few rows:")
print(df.head())

print("\nDataFrame info:")
df.info()

print("\nStatistics:")
print(df.describe())