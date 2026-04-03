import pandas as pd

df = pd.DataFrame({
    "math": [80, 90, 70],
    "science": [85, 88, 75]
})

df["total"] = df["math"] + df["science"]

print(df)