import json
import subprocess
import sys
from pathlib import Path
from logger import log_prediction
from time import perf_counter
from flask import Flask, request, jsonify
from predict import predict_revenue

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "A JSON object is required"
        }), 400

    country = data.get("country", "all")
    date = data.get("date")

    if not isinstance(country, str) or not country.strip():
        return jsonify({
            "error": "A valid country is required"
        }), 400

    if not isinstance(date, str) or not date:
        return jsonify({
            "error": "Forecast date is required"
        }), 400

    try:
        start_time = perf_counter()
        prediction = predict_revenue(country, date)
        duration = (perf_counter() - start_time) * 1000
        log_prediction(
    country,
    date,
    prediction,
    duration
)


        return jsonify({
            "country": country,
            "forecast_date": date,
            "predicted_revenue": prediction,
            "model": "historical_baseline"
        })

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400

@app.route("/logs", methods=["GET"])
def get_logs():

    log_file = Path("logs/predictions.jsonl")

    if not log_file.exists():
        return jsonify([])

    with log_file.open(encoding="utf-8") as file:
        records = [
            json.loads(line)
            for line in file
            if line.strip()
        ]

    return jsonify(records)


@app.route("/train", methods=["POST"])
def train():

    result = subprocess.run(
        [sys.executable, "train.py"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return jsonify({
            "status": "failed"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Model evaluation completed",
        "results": result.stdout
    })

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )