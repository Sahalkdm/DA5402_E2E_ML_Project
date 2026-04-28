import pandas as pd
import joblib
import time
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from pathlib import Path
from utils import load_config, get_path

CONFIG = load_config()

INPUT_PATH = get_path(CONFIG["paths"]["injested_data"])
OUT_PATH = get_path(CONFIG["paths"]["processed_data"])

def run():

    start = time.time()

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

    end = time.time()

    print(f"Preprocessing Time: {end-start:.2f}s")


if __name__ == "__main__":
    run()