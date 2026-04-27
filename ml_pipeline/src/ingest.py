import pandas as pd
import os
from pathlib import Path


# RAW_PATH = "data/raw/OLX_cars_dataset00.csv"
# OUT_PATH = "data/processed/ingested.csv"

# Current file -> src/
BASE_DIR = Path(__file__).resolve().parents[1]   # ml_pipeline/

RAW_PATH = BASE_DIR / "data" / "raw" / "OLX_cars_dataset00.csv"
OUT_DIR = BASE_DIR / "data" / "processed"
OUT_PATH = OUT_DIR / "ingested.csv"

def run():
    print(f"Reading file: {RAW_PATH}")

    df = pd.read_csv(RAW_PATH)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    df.drop_duplicates(inplace=True)

    df.to_csv(OUT_PATH, index=False)

    print("Ingestion complete")


if __name__ == "__main__":
    run()