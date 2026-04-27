import pandas as pd
import os
from pathlib import Path
from utils import load_config

CONFIG = load_config()

RAW_PATH = CONFIG["paths"]["raw_data"]
OUT_PATH = CONFIG["paths"]["injested_data"]
OUT_DIR = CONFIG["paths"]["processed_dir"]

def run():
    print(f"Reading file: {RAW_PATH}")

    df = pd.read_csv(RAW_PATH)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    df.drop_duplicates(inplace=True)

    df.to_csv(OUT_PATH, index=False)

    print("Ingestion complete")


if __name__ == "__main__":
    run()