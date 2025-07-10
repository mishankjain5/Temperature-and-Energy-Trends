"""
process_climate_data.py

Processes raw monthly climate CSV files downloaded from the DWD.
Cleans and merges them into a single CSV.

Example usage:
    python src/process_climate_data.py --input_file data/climate_raw/raw --output data/climate_combined.csv
"""

import argparse
import pandas as pd
import os

def process_climate_data(input_file, output):
    """
    Read and clean raw monthly climate data from CSV files, then merge into one file.

    Args:
        input_file (str): Directory containing raw CSV files (e.g., `month_01_raw.csv`).
        output (str): Path to save the cleaned and combined CSV file.
    """
    monthly_dfs = []

    for month in range(1, 13):
        file_path = os.path.join(input_file, f"month_{month:02d}_raw.csv")
        if os.path.exists(file_path):
            df = pd.read_csv(file_path)
            if "Jahr" not in df.columns or "Deutschland" not in df.columns:
                print(f"Skipping {file_path}: missing expected columns.")
                continue
            df = df[["Jahr", "Deutschland"]]
            df.columns = ["year", "temp"]
            df["month"] = month
            monthly_dfs.append(df)
        else:
            print(f"Warning: {file_path} does not exist.")

    if not monthly_dfs:
        print("No valid monthly files found.")
        return

    df_all = pd.concat(monthly_dfs, ignore_index=True)
    df_all = df_all[["year", "month", "temp"]]
    os.makedirs(os.path.dirname(output), exist_ok=True)
    df_all.to_csv(output, index=False)
    print(f"Saved cleaned climate data to {output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Process and merge raw climate CSV files."
    )
    parser.add_argument(
        "--input_file", type=str, required=True,
        help="Directory containing raw monthly CSV files (e.g., data/climate_raw/)."
    )
    parser.add_argument(
        "--output", type=str, required=True,
        help="Path to save cleaned merged CSV file."
    )
    args = parser.parse_args()
    process_climate_data(args.input_file, args.output)
