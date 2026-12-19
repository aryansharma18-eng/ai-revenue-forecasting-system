import pandas as pd
import predict


def test_revenue_prediction(monkeypatch):

    dates = pd.date_range(
        "2019-07-02",
        periods=30
    )

    sample_data = pd.DataFrame({
        "country": ["United Kingdom"] * 30,
        "date": dates,
        "price": [100.0] * 30
    })

    monkeypatch.setattr(
        predict,
        "load_data",
        lambda folder: sample_data
    )

    result = predict.predict_revenue(
        "United Kingdom",
        "2019-08-01"
    )

    assert result == 3000.0