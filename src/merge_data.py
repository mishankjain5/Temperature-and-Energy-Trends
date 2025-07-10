#!/usr/bin/env python3

"""
merge_data.py

Command-line tool to merge two datasets on year and month columns.

Usage:
    python src/merge_data.py \
        --input_file1 data/climate_data.csv \
        --input_file2 data/energy_data.csv \
        --output data/merged/merged_data.csv
"""

import argparse
import pandas as pd
import os

def load_data(input_file1, input_file2):
    """
    Load two CSV files as DataFrames.

    Args:
        input_file1 (str): Path to the first input CSV file.
        input_file2 (str): Path to the second input CSV file.

    Returns:
        tuple: Two pandas DataFrames.
    """
    try:
        df1 = pd.read_csv(input_file1)
        df2 = pd.read_csv(input_file2)
    except Exception as e:
        raise RuntimeError(f"Error loading input files: {e}")
    return df1, df2

def merge_data(df1, df2):
    """
    Merge two DataFrames on 'year' and 'month'.

    Args:
        df1 (DataFrame): First dataset (e.g., climate data).
        df2 (DataFrame): Second dataset (e.g., energy data).

    Returns:
        DataFrame: Merged result.
    """
    merged_df = pd.merge(df2, df1, on=["year", "month"], how="inner")
    return merged_df

def save_data(df, output_path):
    """
    Save merged DataFrame to CSV.

    Args:
        df (DataFrame): DataFrame to save.
        output_path (str): Output file path.
    """
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
    except Exception as e:
        raise RuntimeError(f"Error saving output file: {e}")

def main():
    parser = argparse.ArgumentParser(description="Merge two datasets on 'year' and 'month'.")
    parser.add_argument("--input_file1", required=True, help="Path to the first input CSV file (e.g., climate_data.csv)")
    parser.add_argument("--input_file2", required=True, help="Path to the second input CSV file (e.g., energy_data.csv)")
    parser.add_argument("--output", required=True, help="Path to save the merged output CSV")

    args = parser.parse_args()

    df1, df2 = load_data(args.input_file1, args.input_file2)
    merged_df = merge_data(df1, df2)
    save_data(merged_df, args.output)

    print(f"Merged dataset saved to {args.output}")

if __name__ == "__main__":
    main()
