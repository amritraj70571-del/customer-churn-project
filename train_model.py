import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle
import json

# load data
df = pd.read_csv("data/churn.csv")

# basic cleaning
df.drop("customerID", axis=1, inplace=True)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df.dropna(inplace=True)

# check imbalance
print(df["Churn"].value_counts())

# convert categorical
df = pd.get_dummies(df, drop_first=True)

# split
X = df.drop("Churn_Yes", axis=1)
y = df["Churn_Yes"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# model (balanced fix)
model = RandomForestClassifier(
    n_estimators=200,
    class_weight="balanced",
    random_state=42
)

model.fit(X_train, y_train)

# accuracy
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# save model
pickle.dump(model, open("model.pkl", "wb"))

# save columns
with open("columns.json", "w") as f:
    json.dump(X.columns.tolist(), f)

print("model and columns saved")