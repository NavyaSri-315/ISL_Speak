import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

dataset_path = "dataset"

X = []
y = []

for label in os.listdir(dataset_path):
    csv_file = os.path.join(dataset_path, label, f"{label}.csv")

    if os.path.exists(csv_file):
        data = pd.read_csv(csv_file, header=None)

        X.extend(data.values)
        y.extend([label] * len(data))

print("Total Samples:", len(X))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy*100:.2f}%")

joblib.dump(model, "sign_model.pkl")

print("Model saved as sign_model.pkl")