import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name": ["Manish", "Rahul", None],
    "age": [17, None, 17]
})

print("Original data:\n", df)

print("\nDrop missing rows:")
print(df.dropna())

print("\nFill missing values:")
print(df.fillna("Unknown"))