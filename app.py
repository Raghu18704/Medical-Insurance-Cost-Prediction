from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)


model = pickle.load(open("xgboost_insurance_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    age = float(request.form["age"])
    bmi = float(request.form["bmi"])
    smoker = int(request.form["smoker"])
    children = int(request.form["children"])

    features = np.array([[age, bmi, smoker, children]])
    prediction = model.predict(features)[0]

    return render_template(
        "index.html",
        prediction_text=f"Predicted Insurance Cost: ${prediction:,.2f}"
    )

if __name__ == "__main__":
    app.run(debug=True)