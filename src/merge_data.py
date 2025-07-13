#!/usr/bin/env python3

"""
merge_data.py

Command-line tool to merge two datasets on 'year' and 'month' columns,
typically climate and energy data.

Example:
    python src/merge_data.py \
        --input_file1 data/climate_data.csv \
        --input_file2 data/energy_data.csv \
        --output data/merged/merged_data.csv
"""

import argparse
import logging
import os
import sys

import pandas as pd

# Allow importing from logs/
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from logs.workflow_logging_config import setup_workflow_logging


def load_data(input_file1, input_file2):
    """Load two CSV files into DataFrames.

    Args:
        input_file1 (str): Path to the first input CSV file.
        input_file2 (str): Path to the second input CSV file.

    Returns:
        tuple: (DataFrame1, DataFrame2)

    Raises:
        RuntimeError: If file reading fails.
    """
    logger.info(f"Loading input files:\n 1. {input_file1}\n 2. {input_file2}")
    try:
        df1 = pd.read_csv(input_file1)
        df2 = pd.read_csv(input_file2)
        logger.info("Files loaded successfully.")
        return df1, df2
    except Exception as e:
        logger.error(f"Error loading input files: {e}")
        raise RuntimeError(f"Error loading input files: {e}")


def merge_data(df1, df2):
    """Merge two DataFrames on 'year' and 'month'.

    Args:
        df1 (DataFrame): First dataset (e.g., climate data).
        df2 (DataFrame): Second dataset (e.g., energy data).

    Returns:
        DataFrame: Merged DataFrame.
    """
    logger.info("Merging datasets on ['year', 'month'].")
    merged_df = pd.merge(df2, df1, on=["year", "month"], how="inner")
    logger.info(f"Merged DataFrame shape: {merged_df.shape}")
    return merged_df


def save_data(df, output_path):
    """Save the merged DataFrame to a CSV file.

    Args:
        df (DataFrame): DataFrame to save.
        output_path (str): Output file path.

    Raises:
        RuntimeError: If saving fails.
    """
    logger.info(f"Saving merged data to: {output_path}")
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        logger.info("File saved successfully.")
    except Exception as e:
        logger.error(f"Error saving output file: {e}")
        raise RuntimeError(f"Error saving output file: {e}")


def main():
    """Parse command-line arguments and run the merge process."""
    setup_workflow_logging()
    global logger
    logger = logging.getLogger('workflow_logger')

    parser = argparse.ArgumentParser(description="Merge two datasets on 'year' and 'month'.")
    parser.add_argument(
        "--input_file1",
        required=True,
        help="Path to the first input CSV file (e.g., climate_data.csv)"
    )
    parser.add_argument(
        "--input_file2",
        required=True,
        help="Path to the second input CSV file (e.g., energy_data.csv)"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Path to save the merged output CSV"
    )

    args = parser.parse_args()

    logger.info("Starting dataset merge process.")
    df1, df2 = load_data(args.input_file1, args.input_file2)
    merged_df = merge_data(df1, df2)
    save_data(merged_df, args.output)
    logger.info("Merge process completed.")


if __name__ == "__main__":
    main()
