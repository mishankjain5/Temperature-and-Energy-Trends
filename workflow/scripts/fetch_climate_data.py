#!/usr/bin/env python3
# pylint: disable=import-error, wrong-import-position
# pylint: disable=duplicate-code

"""
fetch_climate_data.py

Fetches monthly air temperature data for Germany from the DWD CDC OpenData API.
Saves each month's raw data as a CSV into the specified output directory.

Example:
    python src/fetch_climate_data.py --output data/raw/climate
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

def fetch_climate_data(output_dir):
    """Download and save raw monthly temperature data from DWD.

    Args:
        output_dir (str): Path to the directory where monthly CSV files will be saved.
    """
    logger.info("Creating output directory: %s", output_dir)
    os.makedirs(output_dir, exist_ok=True)

    base_url = (
        "https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/monthly/"
        "air_temperature_mean/regional_averages_tm_{:02d}.txt"
    )

    for month in range(1, 13):
        url = base_url.format(month)
        logger.info("Fetching data for month %02d from: %s", month, url)

        try:
            df_raw = pd.read_csv(
                url,
                sep=';',
                decimal=',',
                skiprows=1,
                encoding='latin1'
            )

            raw_path = os.path.join(output_dir, f"month_{month:02d}_raw.csv")
            df_raw.to_csv(raw_path, index=False)
            logger.info("Saved raw data: %s", raw_path)

        except (pd.errors.ParserError, FileNotFoundError, IOError) as e:
            logger.error("Failed to fetch or save data for month %02d: %s", month, str(e))

def main():
    """Parse command-line arguments and initiate data fetching."""
    setup_workflow_logging()
    parser = argparse.ArgumentParser(
        description="Fetch monthly climate data from the DWD CDC OpenData API."
    )
    parser.add_argument(
        "--output",
        type=str,
        required=True,
        help="Directory to store raw monthly CSV files."
    )
    args = parser.parse_args()

    logger.info("Starting climate data fetch job.")
    fetch_climate_data(args.output)
    logger.info("Data fetch complete.")


if __name__ == "__main__":
    main()
