import pandas as pd
from pathlib import Path


def load_data(data_folder):
    files = sorted(Path(data_folder).glob("*.json"))
    all_data = []

    for file in files:
        print(f"Loading: {file.name}")

        df = pd.read_json(file)

        df = df.rename(columns={
            "StreamID": "stream_id",
            "TimesViewed": "times_viewed",
            "total_price": "price"
        })

        df["date"] = pd.to_datetime(
            df[["year", "month", "day"]],
            errors="coerce"
        )

        all_data.append(df)

    combined_data = pd.concat(
        all_data,
        ignore_index=True
    )

    return combined_data


if __name__ == "__main__":
    data = load_data("data/cs-train")

    print("\nDataset shape:", data.shape)

    print("\nFirst 5 records:")
    print(data.head())

    print("\nMissing values:")
    print(data.isnull().sum())

    print("\nDate range:")
    print(data["date"].min(), data["date"].max())