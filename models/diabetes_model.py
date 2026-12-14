import numpy as np
import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "diabetes.csv"
MODEL_PATH = BASE_DIR / "models" / "diabetes_model.npz"

FEATURES = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age"
]

# Columns where zero represents missing information
ZERO_MISSING = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]


def sigmoid(z):
    z = np.clip(z, -500, 500)
    return 1 / (1 + np.exp(-z))


def train_model():

    data = pd.read_csv(DATA_PATH)

    X = data[FEATURES].to_numpy(dtype=float)
    y = data["y"].to_numpy(dtype=float)

    # Replace missing zero values with column medians
    medians = np.zeros(len(FEATURES))

    for i, feature in enumerate(FEATURES):
        column = X[:, i]

        if feature in ZERO_MISSING:
            valid = column[column != 0]
        else:
            valid = column

        medians[i] = np.median(valid)
        X[:, i] = np.where(column == 0, medians[i], column)

    # Shuffle and split dataset
    rng = np.random.default_rng(42)

    indices = rng.permutation(len(y))
    split = int(len(y) * 0.8)

    train_idx = indices[:split]
    test_idx = indices[split:]

    X_train = X[train_idx]
    X_test = X[test_idx]

    y_train = y[train_idx]
    y_test = y[test_idx]

    # Standardize features
    means = X_train.mean(axis=0)
    stds = X_train.std(axis=0)

    stds[stds == 0] = 1

    X_train = (X_train - means) / stds
    X_test = (X_test - means) / stds

    # Logistic Regression
    weights = np.zeros(X_train.shape[1])
    bias = 0.0

    learning_rate = 0.01
    epochs = 5000

    for _ in range(epochs):

        predictions = sigmoid(
            np.dot(X_train, weights) + bias
        )

        error = predictions - y_train

        dw = np.dot(X_train.T, error) / len(y_train)
        db = np.mean(error)

        weights -= learning_rate * dw
        bias -= learning_rate * db

    # Evaluate model
    probabilities = sigmoid(
        np.dot(X_test, weights) + bias
    )

    predicted_classes = (probabilities >= 0.5).astype(int)

    accuracy = np.mean(
        predicted_classes == y_test
    )

    # Save trained model
    np.savez(
        MODEL_PATH,
        weights=weights,
        bias=bias,
        means=means,
        stds=stds,
        medians=medians
    )

    return float(accuracy)


def predict_diabetes(input_data):

    if not MODEL_PATH.exists():
        train_model()

    model = np.load(MODEL_PATH)

    values = np.array(input_data, dtype=float)

    for i, feature in enumerate(FEATURES):
        if feature in ZERO_MISSING and values[i] == 0:
            values[i] = model["medians"][i]

    values = (
        values - model["means"]
    ) / model["stds"]

    probability = sigmoid(
        np.dot(values, model["weights"]) + model["bias"]
    )

    prediction = int(probability >= 0.5)

    return prediction, float(probability)