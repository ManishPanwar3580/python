import pandas as pd

data = {
    "name": ["Manish", "Rahul", "Priya"],
    "age": [17, 18, 17],
    "height": [5.8, 5.9, 5.6]
}

df = pd.DataFrame(data)

print("Only age column:")
print(df["age"])

print("\nType of column:")
print(type(df["age"]))