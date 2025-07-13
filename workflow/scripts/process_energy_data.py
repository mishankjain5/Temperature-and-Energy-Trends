#!/usr/bin/env python3
# pylint: disable=import-error, wrong-import-position
# pylint: disable=duplicate-code

"""
process_energy_data.py

Processes hourly energy load data (MW) into monthly total energy (MWh).
Handles timezone conversion and calendar month resampling.

Example usage:
    python src/process_energy_data.py \
        --input_file data/raw/energy/time_series_60min_singleindex.csv \
        --output data/processed/energy_data.csv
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

def process_energy_data(input_file, output_path):
    """Convert hourly energy load (MW) to monthly total energy (MWh).

    Args:
        input_file (str): Path to raw hourly CSV file.
        output_path (str): Path to save the processed monthly data.
    
    Raises:
        RuntimeError: If processing or saving fails.
    """
    logger.info("Loading raw energy data from: %s", input_file)
    try:
        df = pd.read_csv(
            input_file,
            sep=",",
            parse_dates=["utc_timestamp"],
            index_col="utc_timestamp",
            na_values=["", "nan"]
        )
    except Exception as e:
        logger.error("Failed to read input file: %s", e)
        raise RuntimeError("Could not read input file") from e

    try:
        df_de = df[["DE_load_actual_entsoe_transparency"]].copy()
        df_de.index = df_de.index.tz_convert("Europe/Berlin")

        monthly_energy = (
            df_de
            .resample("ME")
            .sum()
            .rename(columns={"DE_load_actual_entsoe_transparency": "monthly_energy_MWh"})
        )

        monthly_energy = monthly_energy.reset_index()
        monthly_energy["year"] = monthly_energy["utc_timestamp"].dt.year
        monthly_energy["month"] = monthly_energy["utc_timestamp"].dt.month

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        monthly_energy.to_csv(output_path, index=False)

        logger.info("Saved processed monthly energy data to %s", output_path)
    except Exception as e:
        logger.error("Error processing energy data: %s", e)
        raise RuntimeError("Data processing failed") from e


def main():
    """Parse command-line arguments and run energy data processing."""
    setup_workflow_logging()
    parser = argparse.ArgumentParser(
        description="Convert hourly energy data to monthly totals (MWh)."
    )
    parser.add_argument(
        "--input_file", type=str, required=True,
        help="Path to the raw hourly dataset (e.g., time_series_60min_singleindex.csv)"
    )
    parser.add_argument(
        "--output", type=str, required=True,
        help="Path to save the processed monthly dataset."
    )

    args = parser.parse_args()
    logger.info("Starting energy data processing workflow.")
    process_energy_data(args.input_file, args.output)
    logger.info("Energy data processing completed successfully.")


if __name__ == "__main__":
    main()
