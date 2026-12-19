import numpy as np
from features import features

# Input features and prediction target
X = features[
    [
        "revenue_last_7_days",
        "revenue_last_30_days"
    ]
].to_numpy()

y = features["target_next_30_days"].to_numpy()

# Chronological split with a 29-day gap
split = int(len(features) * 0.8)

X_train = X[:split - 29]
y_train = y[:split - 29]

X_test = X[split:]
y_test = y[split:]

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# Standardize features using training data only
mean = X_train.mean(axis=0)
std = X_train.std(axis=0)
std = np.where(std == 0, 1, std)

X_train_scaled = (X_train - mean) / std
X_test_scaled = (X_test - mean) / std


def evaluate(name, predictions):
    mae = np.mean(np.abs(y_test - predictions))
    rmse = np.sqrt(np.mean((y_test - predictions) ** 2))

    print(f"\n{name}")
    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")


# Model 1: Historical Baseline
baseline_predictions = X_test[:, 1]

evaluate("Historical Baseline", baseline_predictions)


# Model 2: Linear Regression
def linear_features(X):
    return np.column_stack([
        np.ones(len(X)),
        X
    ])


linear_weights = np.linalg.lstsq(
    linear_features(X_train_scaled),
    y_train,
    rcond=None
)[0]

linear_predictions = (
    linear_features(X_test_scaled) @ linear_weights
)

evaluate("Linear Regression", linear_predictions)


# Model 3: Polynomial Regression
def polynomial_features(X):
    return np.column_stack([
        np.ones(len(X)),
        X[:, 0],
        X[:, 1],
        X[:, 0] ** 2,
        X[:, 1] ** 2,
        X[:, 0] * X[:, 1]
    ])


polynomial_weights = np.linalg.lstsq(
    polynomial_features(X_train_scaled),
    y_train,
    rcond=None
)[0]

polynomial_predictions = (
    polynomial_features(X_test_scaled)
    @ polynomial_weights
)

evaluate("Polynomial Regression", polynomial_predictions)

import matplotlib.pyplot as plt
from pathlib import Path

Path("visualizations").mkdir(exist_ok=True)

model_names = [
    "Baseline",
    "Linear Regression",
    "Polynomial Regression"
]

all_predictions = [
    baseline_predictions,
    linear_predictions,
    polynomial_predictions
]

mae_scores = [
    np.mean(np.abs(y_test - pred))
    for pred in all_predictions
]

rmse_scores = [
    np.sqrt(np.mean((y_test - pred) ** 2))
    for pred in all_predictions
]

positions = np.arange(len(model_names))

plt.figure(figsize=(10, 6))

plt.bar(positions - 0.2, mae_scores, 0.4, label="MAE")
plt.bar(positions + 0.2, rmse_scores, 0.4, label="RMSE")

plt.xticks(positions, model_names)
plt.title("Forecasting Model Comparison")
plt.ylabel("Prediction Error")
plt.legend()
plt.tight_layout()

plt.savefig(
    "visualizations/model_comparison.png",
    dpi=200
)

plt.close()

# Actual vs predicted visualization

dates = features.index[split:]

plt.figure(figsize=(12, 6))

plt.plot(dates, y_test, label="Actual Revenue")
plt.plot(dates, baseline_predictions, label="Baseline")
plt.plot(dates, linear_predictions, label="Linear Regression")
plt.plot(dates, polynomial_predictions, label="Polynomial Regression")

plt.title("Actual vs Predicted 30-Day Revenue")
plt.xlabel("Forecast Date")
plt.ylabel("Revenue")
plt.legend()
plt.tight_layout()

plt.savefig(
    "visualizations/actual_vs_predicted.png",
    dpi=200
)

plt.close()

print("\nModel comparison graphs saved successfully.")