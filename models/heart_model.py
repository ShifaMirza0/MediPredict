import numpy as np
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "heart_disease.csv"
MODEL_PATH = BASE_DIR / "models" / "heart_model.npz"

FEATURES = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal"
]


def sigmoid(z):
    z = np.clip(z, -500, 500)
    return 1 / (1 + np.exp(-z))


def train_model():

    data = pd.read_csv(DATA_PATH)

    X = data[FEATURES].to_numpy(dtype=float)
    y = data["target"].to_numpy(dtype=float)

    # Split data into training and testing sets
    rng = np.random.default_rng(42)

    train_indices = []
    test_indices = []

    for class_value in [0, 1]:

        class_indices = np.where(y == class_value)[0]
        rng.shuffle(class_indices)

        split_point = int(len(class_indices) * 0.8)

        train_indices.extend(class_indices[:split_point])
        test_indices.extend(class_indices[split_point:])

    train_indices = np.array(train_indices)
    test_indices = np.array(test_indices)

    X_train = X[train_indices]
    X_test = X[test_indices]

    y_train = y[train_indices]
    y_test = y[test_indices]

    # Standardize features
    means = X_train.mean(axis=0)
    stds = X_train.std(axis=0)

    stds[stds == 0] = 1

    X_train = (X_train - means) / stds
    X_test = (X_test - means) / stds

    # Initialize model parameters
    weights = np.zeros(X_train.shape[1])
    bias = 0.0

    learning_rate = 0.03
    epochs = 5000
    regularization = 0.01

    # Train Logistic Regression
    for epoch in range(epochs):

        predictions = sigmoid(np.dot(X_train, weights) + bias)

        error = predictions - y_train

        dw = (
            np.dot(X_train.T, error) / len(y_train)
            + regularization * weights
        )

        db = np.mean(error)

        weights -= learning_rate * dw
        bias -= learning_rate * db

    # Evaluate model
    test_probabilities = sigmoid(
        np.dot(X_test, weights) + bias
    )

    test_predictions = (test_probabilities >= 0.5).astype(int)

    accuracy = np.mean(test_predictions == y_test)

    # Save trained model
    np.savez(
        MODEL_PATH,
        weights=weights,
        bias=bias,
        means=means,
        stds=stds
    )

    print("Heart disease model trained successfully!")
    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))
    print("Model Accuracy:", round(accuracy * 100, 2), "%")

    return accuracy


def predict_heart_disease(input_data):

    model = np.load(MODEL_PATH)

    weights = model["weights"]
    bias = model["bias"]
    means = model["means"]
    stds = model["stds"]

    values = np.array(input_data, dtype=float)

    values = (values - means) / stds

    probability = sigmoid(
        np.dot(values, weights) + bias
    )

    prediction = int(probability >= 0.5)

    return prediction, float(probability)