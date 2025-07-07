"""
fetch_climate_data.py

Fetches monthly air temperature data for Germany from the DWD CDC OpenData API.
Saves each month's raw and cleaned data into a specified directory.

Example usage:
    python fetch_climate_data.py --output_dir data/climate_raw
"""

import argparse
import pandas as pd
import os

def fetch_climate_data(output_dir):
    """
    Download and store raw and minimally parsed monthly climate data.

    Args:
        output_dir (str): Path to the directory where the monthly CSV files will be saved.
    """
    base_url = (
        "https://opendata.dwd.de/climate_environment/CDC/regional_averages_DE/monthly/"
        "air_temperature_mean/regional_averages_tm_{:02d}.txt"
    )

    raw_dir = os.path.join(output_dir, "raw")
    os.makedirs(raw_dir, exist_ok=True)

    for month in range(1, 13):
        url = base_url.format(month)
        try:
            df_raw = pd.read_csv(
                url,
                sep=';',
                decimal=',',
                skiprows=1,
                encoding='latin1'
            )
            # Save raw CSV
            raw_path = os.path.join(raw_dir, f"month_{month:02d}_raw.csv")
            df_raw.to_csv(raw_path, index=False)

            print(f"Saved raw data: {raw_path}")

        except Exception as e:
            print(f"Failed to fetch or save raw data for month {month}: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Fetch climate data from DWD for all 12 months."
    )
    parser.add_argument(
        "--output_dir", type=str, required=True,
        help="Directory to store raw monthly CSV files."
    )
    args = parser.parse_args()
    fetch_climate_data(args.output_dir)
