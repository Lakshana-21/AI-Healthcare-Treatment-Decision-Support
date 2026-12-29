from flask import Flask, render_template, request
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

# Synthetic teaching data only. This is not clinical evidence.
TRAINING_DATA = pd.DataFrame([
    {"fever":1,"cough":1,"fatigue":1,"headache":0,"label":"Flu-like pattern"},
    {"fever":1,"cough":1,"fatigue":0,"headache":1,"label":"Flu-like pattern"},
    {"fever":0,"cough":1,"fatigue":0,"headache":0,"label":"Cold-like pattern"},
    {"fever":0,"cough":1,"fatigue":1,"headache":0,"label":"Cold-like pattern"},
    {"fever":0,"cough":0,"fatigue":1,"headache":1,"label":"General fatigue pattern"},
    {"fever":0,"cough":0,"fatigue":1,"headache":0,"label":"General fatigue pattern"},
    {"fever":1,"cough":0,"fatigue":1,"headache":1,"label":"Fever-associated pattern"},
    {"fever":1,"cough":0,"fatigue":0,"headache":1,"label":"Fever-associated pattern"},
])
FEATURES = ["fever", "cough", "fatigue", "headache"]
model = DecisionTreeClassifier(random_state=42, max_depth=3)
model.fit(TRAINING_DATA[FEATURES], TRAINING_DATA["label"])

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        values = {feature: int(feature in request.form) for feature in FEATURES}
        prediction = model.predict(pd.DataFrame([values]))[0]
        result = {
            "pattern": prediction,
            "note": "This is a classroom demonstration based on synthetic data, not a diagnosis."
        }
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
