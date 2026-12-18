from pathlib import Path
import math
import pandas as pd
from flask import Flask, jsonify, request, send_from_directory
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

BASE = Path(__file__).parent
FEATURES = ["Irradiance_W_m2", "Power_kW", "Temperature_C"]

# Same steps and settings as the notebook
df = pd.read_csv(BASE / "solar_data.csv")
X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df["Class"], test_size=0.2, random_state=42, stratify=df["Class"])
model = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=42)
model.fit(X_train, y_train)
accuracy = accuracy_score(y_test, model.predict(X_test))

app = Flask(__name__, static_folder=str(BASE.parent / "frontend"), static_url_path="")


@app.get("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.get("/api/info")
def info():
    return jsonify(accuracy=accuracy, test_rows=len(y_test), rows=len(df),
                   ranges={f: [float(df[f].min()), float(df[f].max())] for f in FEATURES})


@app.post("/api/predict")
def predict():
    data = request.get_json(silent=True) or {}
    try:
        values = {f: float(data[f]) for f in FEATURES}
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Enter a number in all three fields."), 400
    if not all(math.isfinite(v) and v >= 0 for v in values.values()):
        return jsonify(error="Values must be zero or higher."), 400
    row = pd.DataFrame([values])
    outside = [f for f in FEATURES if not df[f].min() <= values[f] <= df[f].max()]
    return jsonify(condition=model.predict(row)[0], outside_range=outside)


if __name__ == "__main__":
    app.run(debug=True)
