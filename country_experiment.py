import pandas as pd
from ingestion import load_data

df = load_data("data/cs-train")

# Select a specific country
country = "United Kingdom"

country_data = df[df["country"] == country]

# Calculate daily revenue
daily_revenue = (
    country_data.groupby("date")["price"]
    .sum()
    .sort_index()
)

print("\nSelected country:", country)
print("Total transactions:", len(country_data))
print("Total revenue:", country_data["price"].sum())

print("\nDaily revenue:")
print(daily_revenue.head(10))