#!/usr/bin/env python3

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

# Allow importing from logs/
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from logs.workflow_logging_config import setup_workflow_logging


def fetch_climate_data(output_dir):
    """Download and save raw monthly temperature data from DWD.

    Args:
        output_dir (str): Path to the directory where monthly CSV files will be saved.
    """
    logger.info(f"Creating output directory: {output_dir}")
    os.makedirs(output_dir, exist_ok=True)

    base_url = (
        "https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/monthly/"
        "air_temperature_mean/regional_averages_tm_{:02d}.txt"
    )

    for month in range(1, 13):
        url = base_url.format(month)
        logger.info(f"Fetching data for month {month:02d} from: {url}")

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
            logger.info(f"Saved raw data: {raw_path}")

        except Exception as e:
            logger.error(f"Failed to fetch or save data for month {month:02d}: {e}")


def main():
    """Parse command-line arguments and initiate data fetching."""
    setup_workflow_logging()
    global logger
    logger = logging.getLogger('workflow_logger')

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
