import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_PATH = BASE_DIR / "data" / "processed" / "ingested.csv"

OUT_PATH = BASE_DIR / "data" / "processed"/ "preprocessed_v1.pkl"

def run():
    df = pd.read_csv(INPUT_PATH)

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Remove missing target
    df = df.dropna(subset=["Price"])

    # Features
    X = df[
        [
            "Make",
            "Model",
            "Year",
            "KM's driven",
            "Fuel",
            "Registration city",
            "Transmission",
            "Condition",
            "Seller Location"
        ]
    ]

    y = df["Price"]

    numeric_features = ["Year", "KM's driven"]

    categorical_features = [
        "Make",
        "Model",
        "Fuel",
        "Registration city",
        "Transmission",
        "Condition",
        "Seller Location"
    ]

    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median"))
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features)
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42
    )

    joblib.dump(
        (X_train, X_test, y_train, y_test, preprocessor),
        OUT_PATH
    )

    print("Preprocessing completed successfully")


if __name__ == "__main__":
    run()