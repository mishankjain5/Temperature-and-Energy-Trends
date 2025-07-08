#!/usr/bin/env python3

"""
merge_data.py

Command-line tool to merge climate and energy datasets on year and month.

Usage:
    python merge_data.py --climate data/climate_data.csv --energy data/energy_data.csv --output results/merged_data.csv
"""

import argparse
import pandas as pd
import os


def load_data(climate_path, energy_path):
    """
    Load climate and energy datasets from CSV files.

    Args:
        climate_path (str): Path to the climate data CSV file.
        energy_path (str): Path to the energy data CSV file.

    Returns:
        tuple: Two pandas DataFrames (climate_df, energy_df).

    Raises:
        RuntimeError: If reading any input file fails.
    """
    try:
        climate_df = pd.read_csv(climate_path)
        energy_df = pd.read_csv(energy_path)
    except Exception as e:
        raise RuntimeError(f"Error loading input files: {e}")
    return climate_df, energy_df


def merge_data(climate_df, energy_df):
    """
    Merge energy and climate datasets on 'year' and 'month'.

    Args:
        climate_df (DataFrame): Climate or anomaly data with 'year' and 'month'.
        energy_df (DataFrame): Energy data with 'year', 'month', and energy usage.

    Returns:
        DataFrame: Merged dataset.
    """
    merged_df = pd.merge(energy_df, climate_df, on=["year", "month"], how="inner")
    return merged_df


def save_data(df, output_path):
    """
    Save merged DataFrame to a CSV file.

    Args:
        df (DataFrame): Data to save.
        output_path (str): Destination path for the output CSV file.

    Raises:
        RuntimeError: If writing the file fails.
    """
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
    except Exception as e:
        raise RuntimeError(f"Error saving output file: {e}")


def main():
    """
    Command-line interface for merging climate and energy datasets.
    """
    parser = argparse.ArgumentParser(
        description="Merge climate and energy datasets on year and month."
    )
    parser.add_argument("--climate", required=True, help="Path to climate_data.csv")
    parser.add_argument("--energy", required=True, help="Path to energy_data.csv")
    parser.add_argument("--output", required=True, help="Path to save merged output CSV")

    args = parser.parse_args()

    climate_df, energy_df = load_data(args.climate, args.energy)
    merged_df = merge_data(climate_df, energy_df)
    save_data(merged_df, args.output)
    print(f"Merged dataset saved to {args.output}")


if __name__ == "__main__":
    main()
