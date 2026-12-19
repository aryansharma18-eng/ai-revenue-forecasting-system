import pandas as pd
from ingestion import load_data
from predict import predict_revenue

production_data = load_data("data/cs-production")

forecast_date = pd.Timestamp("2019-08-01")
end_date = forecast_date + pd.Timedelta(days=29)

if (
    forecast_date < production_data["date"].min()
    or end_date > production_data["date"].max()
):
    raise ValueError("Actual revenue window is unavailable")

for country in ["United Kingdom", "all"]:

    prediction = predict_revenue(
        country,
        "2019-08-01"
    )

    actual_data = production_data[
        (production_data["date"] >= forecast_date) &
        (production_data["date"] <= end_date)
    ]

    if country != "all":
        actual_data = actual_data[
            actual_data["country"] == country
        ]

    actual = actual_data["price"].sum()

    absolute_error = abs(actual - prediction)

    print(f"\nCountry: {country}")
    print(f"Predicted revenue: {prediction:.2f}")
    print(f"Actual revenue: {actual:.2f}")
    print(f"Absolute error: {absolute_error:.2f}")