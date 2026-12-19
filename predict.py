import pandas as pd
from ingestion import load_data


def predict_revenue(country, forecast_date):
    df = load_data("data/cs-train")

    forecast_date = pd.Timestamp(forecast_date).normalize()

    start_date = forecast_date - pd.Timedelta(days=30)
    end_date = forecast_date - pd.Timedelta(days=1)

    if start_date < df["date"].min():
        raise ValueError("Insufficient historical data")

    if end_date > df["date"].max():
        raise ValueError("Historical data is unavailable")

    if country.lower() != "all":
        df = df[
            df["country"].str.lower() == country.lower()
        ]

        if df.empty:
            raise ValueError("Country not found")

    historical_data = df[
        (df["date"] >= start_date) &
        (df["date"] <= end_date)
    ]

    prediction = historical_data["price"].sum()

    return round(float(prediction), 2)


if __name__ == "__main__":
    print("\nUnited Kingdom forecast:")
    print(predict_revenue("United Kingdom", "2019-08-01"))

    print("\nGlobal revenue forecast:")
    print(predict_revenue("all", "2019-08-01"))