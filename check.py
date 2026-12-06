import pandas as pd
df = pd.read_csv("sdud_2024.csv", nrows=5)
print(df.columns.tolist())
print(df.head())