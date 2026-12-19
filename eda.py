import pandas as pd
from ingestion import load_data

df = load_data("data/cs-train")

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

print("\n--- DATA QUALITY REPORT ---")

print("\nTotal records:", len(df))

print("\nData types:")
print(df.dtypes)

print("\nDuplicate records:", df.duplicated().sum())

print("\nMissing or invalid prices:", df["price"].isna().sum())

print("\nNegative prices:", (df["price"] < 0).sum())

print("\nZero prices:", (df["price"] == 0).sum())

print("\nUnique countries:", df["country"].nunique())

print("\nTop 10 countries by transaction count:")
print(df["country"].value_counts().head(10))

print("\nPrice statistics:")
print(df["price"].describe())

import matplotlib.pyplot as plt
from pathlib import Path

Path("visualizations").mkdir(exist_ok=True)

monthly_revenue = (
    df.groupby(df["date"].dt.to_period("M"))["price"]
    .sum()
)

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o",
    color="royalblue"
)

plt.title("Monthly Recorded Revenue")
plt.xlabel("Month")
plt.ylabel("Total Recorded Price")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualizations/monthly_revenue.png",
    dpi=200
)

plt.close()

print("\nMonthly revenue graph saved successfully.")

print("\nNegative price transactions:")
print(
    df.loc[
        df["price"] < 0,
        ["country", "date", "price", "times_viewed"]
    ]
)

print("\nFive highest-priced transactions:")
print(
    df.nlargest(5, "price")[
        ["country", "date", "price", "times_viewed"]
    ]
)