#!/usr/bin/env python3
# pylint: disable=import-error, wrong-import-position
# pylint: disable=duplicate-code

"""
merge_data.py

Command-line tool to merge two datasets on 'year' and 'month' columns,
typically climate and energy data.

Example:
    python src/merge_data.py \
        --input_file1 data/processed/climate_data.csv \
        --input_file2 data/processed/energy_data.csv \
        --output data/merged/merged_data.csv
"""

import argparse
import logging
import os
import sys

import pandas as pd

# Enable import of custom logger config
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from logs.workflow_logging_config import setup_workflow_logging  # noqa: E402

logger = logging.getLogger(__name__)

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
    logger.info("Loading input files:\n 1. %s\n 2. %s", input_file1, input_file2)
    try:
        df1 = pd.read_csv(input_file1)
        df2 = pd.read_csv(input_file2)
        logger.info("Files loaded successfully.")
        return df1, df2
    except Exception as e:
        logger.error("Error loading input files: %s", e)
        raise RuntimeError("Error loading input files") from e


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
    logger.info("Merged DataFrame shape: %s", merged_df.shape)
    return merged_df


def save_data(df, output_path):
    """Save the merged DataFrame to a CSV file.

    Args:
        df (DataFrame): DataFrame to save.
        output_path (str): Output file path.

    Raises:
        RuntimeError: If saving fails.
    """
    logger.info("Saving merged data to: %s", output_path)
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        logger.info("File saved successfully.")
    except Exception as e:
        logger.error("Error saving output file: %s", e)
        raise RuntimeError("Error saving output file") from e


def main():
    """Parse command-line arguments and run the merge process."""
    setup_workflow_logging()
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
