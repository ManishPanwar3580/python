import pandas as pd

df = pd.DataFrame({
    "name": ["Manish", "Rahul", "Priya", "Aman"],
    "age": [17, 18, 17, 19],
    "height": [5.8, 5.9, 5.6, 6.0]
})

print("Single column:")
print(df["name"])

print("\nMultiple columns:")
print(df[["name", "age"]])

print("\nFirst row:")
print(df.iloc[0])

print("\nRow where age > 17:")
print(df[df["age"] > 17])
