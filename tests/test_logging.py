import json
from logger import log_prediction


def test_prediction_logging(tmp_path):

    log_file = tmp_path / "test_predictions.jsonl"

    log_prediction(
        "United Kingdom",
        "2019-08-01",
        1000.0,
        25.0,
        log_path=log_file
    )

    assert log_file.exists()

    record = json.loads(
        log_file.read_text(encoding="utf-8")
    )

    assert record["country"] == "United Kingdom"
    assert record["prediction"] == 1000.0
    assert record["duration_ms"] == 25.0