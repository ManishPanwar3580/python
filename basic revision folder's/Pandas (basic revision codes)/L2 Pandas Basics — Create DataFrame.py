import pandas as pd

data = {
    "name": ["Manish", "Rahul", "Priya"],
    "age": [17, 18, 17],
    "height": [5.8, 5.9, 5.6]
}

df = pd.DataFrame(data)

print(df)
print("\nType of df:", type(df))