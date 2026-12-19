import pandas as pd
from ingestion import load_data

df = load_data("data/cs-train")

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

daily_revenue = (
    df.groupby("date")["price"]
    .sum()
    .sort_index()
)

all_dates = pd.date_range(
    daily_revenue.index.min(),
    daily_revenue.index.max(),
    freq="D"
)

missing_dates = all_dates.difference(
    daily_revenue.index
)

print("Days without records:", len(missing_dates))

daily_revenue = daily_revenue.reindex(
    all_dates,
    fill_value=0
)

features = pd.DataFrame({
    "daily_revenue": daily_revenue
})

features["revenue_last_7_days"] = (
    daily_revenue.shift(1).rolling(7).sum()
)

features["revenue_last_30_days"] = (
    daily_revenue.shift(1).rolling(30).sum()
)

features["target_next_30_days"] = (
    daily_revenue.rolling(30).sum().shift(-29)
)

features = features.dropna()

print("\nFeature dataset:")
print(features.head())

print("\nFeature dataset shape:")
print(features.shape)