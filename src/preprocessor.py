import pandas as pd
from sklearn.model_selection import train_test_split
import os

os.makedirs("data/processed", exist_ok=True)
data = pd.read_csv("data/raw/winequality-red.csv")

print(data.dtypes) # all the data is numerical so no encoding
y = data["quality"]
X = data.drop("quality", axis =1)

# we don't need to imput the data because as we have earlier seen, it has no NA values 

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size =0.2, random_state =5)

X_train.to_csv("data/processed/X_train.csv", index = False)
X_test.to_csv("data/processed/X_test.csv", index = False)
y_train.to_csv("data/processed/y_train.csv", index = False)
y_test.to_csv("data/processed/y_test.csv", index = False)
