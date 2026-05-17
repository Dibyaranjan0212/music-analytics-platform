import pandas as pd
import os
from datetime import datetime

SOURCE_FILE = "data/source/dataset.csv"
RAW_OUTPUT_PATH = "data/raw/tracks/"

def read_source_data(file_path):

    print("\nReading source dataset...")

    df = pd.read_csv(file_path)

    print(f"Total Records Found: {len(df)}")

    return df


# ---------------------------------------------------
# Add Metadata Columns
# ---------------------------------------------------

def add_metadata(df):

    print("\nAdding ingestion metadata...")

    df["ingestion_timestamp"] = datetime.now()

    df["data_source"] = "spotify_csv_dataset"

    return df


# ---------------------------------------------------
# Save Raw Data as Parquet
# ---------------------------------------------------

def save_raw_parquet(df, output_path):

    print("\nSaving raw parquet files...")

    current_date = datetime.now().strftime("%Y-%m-%d")

    partition_path = os.path.join(
        output_path,
        f"ingestion_date={current_date}"
    )

    os.makedirs(partition_path, exist_ok=True)

    output_file = os.path.join(
        partition_path,
        "spotify_tracks.parquet"
    )

    df.to_parquet(
        output_file,
        index=False
    )

    print(f"Raw parquet saved:")
    print(output_file)


# ---------------------------------------------------
# Main Pipeline
# ---------------------------------------------------

def run_pipeline():

    print("\nStarting Raw Data Ingestion Pipeline...")

    # Step 1
    df = read_source_data(SOURCE_FILE)

    # Step 2
    df = add_metadata(df)

    # Step 3
    save_raw_parquet(df, RAW_OUTPUT_PATH)

    print("\nRaw Data Ingestion Completed Successfully!")


# ---------------------------------------------------
# Entry Point
# ---------------------------------------------------

if __name__ == "__main__":

    run_pipeline()