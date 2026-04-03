import pandas as pd

df = pd.DataFrame({
    "name": ["Manish", "Rahul", "Priya"],
    "age": [17, 18, 17]
})

df["height"] = [5.8, 5.9, 5.6]
print("After adding column:\n", df)

df = df.drop(columns=["age"])
print("\nAfter deleting age column:\n", df)
