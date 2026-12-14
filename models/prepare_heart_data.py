import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "heart_disease.data"
OUTPUT_PATH = BASE_DIR / "data" / "heart_disease.csv"

columns = [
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
    "thal",
    "target"
]

data = pd.read_csv(
    DATA_PATH,
    header=None,
    names=columns,
    na_values="?"
)

data = data.dropna()

data["target"] = (data["target"] > 0).astype(int)

data.to_csv(OUTPUT_PATH, index=False)

print("Heart disease dataset prepared successfully!")
print("Total records:", len(data))
print("Total columns:", len(data.columns))
print(data.head())