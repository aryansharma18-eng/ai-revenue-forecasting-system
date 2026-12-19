import json
from pathlib import Path
from datetime import datetime, timezone


def log_prediction(country, date, prediction, duration,
                   log_path="logs/predictions.jsonl"):

    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "country": country,
        "forecast_date": date,
        "prediction": prediction,
        "duration_ms": round(duration, 2),
        "model_version": "baseline_v1"
    }

    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")