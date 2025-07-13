#!/usr/bin/env python3
# pylint: disable=import-error, wrong-import-position
# pylint: disable=duplicate-code

"""
process_climate_data.py

Processes raw monthly climate CSV files downloaded from the DWD.
Cleans and merges them into a single CSV.

Example usage:
    python src/process_climate_data.py \
        --input_file data/raw/climate \
        --output data/processed/climate_data.csv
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

def process_climate_data(input_dir, output_path):
    """Read and clean raw monthly climate data, then merge into a single file.

    Args:
        input_dir (str): Directory containing raw monthly CSV files
                         (e.g., month_01_raw.csv to month_12_raw.csv).
        output_path (str): Path to save the cleaned and combined CSV file.

    Raises:
        RuntimeError: If no valid data files are found.
    """
    logger.info("Processing climate data from directory: %s", input_dir)
    monthly_dfs = []

    for month in range(1, 13):
        file_path = os.path.join(input_dir, f"month_{month:02d}_raw.csv")
        if os.path.exists(file_path):
            try:
                df = pd.read_csv(file_path)
                if "Jahr" not in df.columns or "Deutschland" not in df.columns:
                    logger.warning("Skipping %s: missing expected columns.", file_path)
                    continue
                df = df[["Jahr", "Deutschland"]]
                df.columns = ["year", "temp"]
                df["month"] = month
                monthly_dfs.append(df)
                logger.info("Processed file for month %02d", month)
            except (pd.errors.ParserError, FileNotFoundError, OSError, UnicodeDecodeError) as e:
                logger.error("Error reading %s: %s", file_path, str(e))
        else:
            logger.warning("File not found: %s", file_path)

    if not monthly_dfs:
        logger.error("No valid monthly files found. Aborting.")
        raise RuntimeError("No valid monthly files found.")

    df_all = pd.concat(monthly_dfs, ignore_index=True)
    df_all = df_all[["year", "month", "temp"]]

    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df_all.to_csv(output_path, index=False)
        logger.info("Saved cleaned climate data to %s", output_path)
    except (OSError, IOError) as e:
        logger.error("Error saving combined climate data: %s", str(e))
        raise RuntimeError("Could not write output file") from e


def main():
    """Parse arguments and run climate data processing."""
    setup_workflow_logging()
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

    logger.info("Starting climate data processing workflow.")
    process_climate_data(args.input_file, args.output)
    logger.info("Climate data processing completed.")


if __name__ == "__main__":
    main()
