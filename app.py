from flask import Flask
from flask import render_template
from flask import request

import joblib

from utils.preprocess import preprocess_transaction

app = Flask(__name__)

model = joblib.load(
    "models/fraud.pkl"
)

scaler = joblib.load(
    "models/scaler.pkl"
)

le = joblib.load(
    "models/label_encoder.pkl"
)

threshold = joblib.load(
    "models/threshold.pkl"
)

threshold_large = joblib.load(
    "models/threshold_large.pkl"
)

columns = joblib.load(
    "models/columns.pkl"
)


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/predict", methods=["POST"])
def predict():

    transaction = {

        "step":
        int(request.form["step"]),

        "type":
        request.form["type"],

        "amount":
        float(request.form["amount"]),

        "oldbalanceOrg":
        float(request.form["oldbalanceOrg"]),

        "newbalanceOrig":
        float(request.form["newbalanceOrig"]),

        "oldbalanceDest":
        float(request.form["oldbalanceDest"]),

        "newbalanceDest":
        float(request.form["newbalanceDest"])

    }

    processed = preprocess_transaction(
        transaction,
        le,
        threshold_large,
        columns
    )

    scaled = scaler.transform(
        processed
    )

    probability = (
        model.predict_proba(
            scaled
        )[0][1]
    )

    prediction = int(
        probability >= threshold
    )

    if prediction == 1:
        result = "Fraud Transaction"
    else:
        result = "Legitimate Transaction"

    return render_template(
        "index.html",
        result=result,
        probability=round(
            probability * 100,
            2
        )
    )


if __name__ == "__main__":

    app.run(debug=True)