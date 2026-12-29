import pandas as pd

data_raw = pd.read_csv("data/raw/winequality-red.csv")
print(f"Orginal data shape: {data_raw.shape} \n Data description: {data_raw.describe()}")
print(f"NA num: {data_raw.isna().sum()} \n Duplicate num: {data_raw.duplicated().sum()}")

data_changed = data_raw.drop_duplicates().copy()
print(f"Cleaned shape: {data_changed.shape}")

data_changed.to_csv("data/raw/winequality-red.csv", index=False)

