import json
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.metrics import accuracy_score, precision_score

os.makedirs("models", exist_ok=True)

X_train = pd.read_csv("data/processed/X_train.csv")
X_test = pd.read_csv("data/processed/X_test.csv")
y_train = pd.read_csv("data/processed/y_train.csv")
y_test = pd.read_csv("data/processed/y_test.csv")

model = RandomForestClassifier(n_estimators =200 ,random_state =5)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

joblib.dump(model, "models/model.pkl")

metrics = {
    "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
    "precision": round(float(precision_score(y_test, y_pred, average="weighted", zero_division=0)), 4),
}

with open("metrics.json", "w") as f:
    json.dump(metrics, f, indent=2)

print("Model saved succesfully")
