import pandas as pd
import os
from pathlib import Path
from utils import load_config, get_path
import time

CONFIG = load_config()

RAW_PATH = get_path(CONFIG["paths"]["raw_data"])
OUT_PATH = get_path(CONFIG["paths"]["injested_data"])
OUT_DIR = Path(get_path(CONFIG["paths"]["processed_dir"]))

def run():
    start = time.time()

    print(f"Reading file: {RAW_PATH}")

    df = pd.read_csv(RAW_PATH)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    df.drop_duplicates(inplace=True)

    df.to_csv(OUT_PATH, index=False)

    end = time.time()

    print("Ingestion complete")
    print(f"Ingest Time: {end-start:.2f}s")


if __name__ == "__main__":
    run()