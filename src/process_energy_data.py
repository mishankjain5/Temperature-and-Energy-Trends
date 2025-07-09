import argparse
import pandas as pd
import os

def process_energy_data(input_file, output_file):
    """
    Process raw hourly energy data (MW) to monthly total energy (MWh),
    converting UTC timestamps to Berlin time and resampling to calendar months.
    """
    # 1. Load CSV with utc_timestamp as datetime index
    df = pd.read_csv(
        input_file,
        sep=",",
        parse_dates=["utc_timestamp"],
        index_col="utc_timestamp",
        na_values=["", "nan"]
    )

    # 2. Select German actual load column
    df_de = df[["DE_load_actual_entsoe_transparency"]].copy()

    # 3. Convert timestamps to Europe/Berlin timezone
    df_de.index = df_de.index.tz_convert("Europe/Berlin")

    # 4. Resample to monthly energy totals (MWh)
    monthly_energy = (
        df_de
        .resample("ME")
        .sum()
        .rename(columns={"DE_load_actual_entsoe_transparency": "monthly_energy_MWh"})
    )

    # 5. Add year and month columns
    monthly_energy = monthly_energy.reset_index()
    monthly_energy["year"] = monthly_energy["utc_timestamp"].dt.year
    monthly_energy["month"] = monthly_energy["utc_timestamp"].dt.month

    # 6. Save to output path
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    monthly_energy.to_csv(output_file, index=False)
    print(f"Saved processed monthly energy data to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Process hourly energy time series data to monthly totals (MWh)."
    )
    parser.add_argument(
        "--input_file", type=str, required=True,
        help="Path to the raw hourly dataset (e.g., time_series_60min_singleindex.csv)"
    )
    parser.add_argument(
        "--output_file", type=str, required=True,
        help="Path to save the processed monthly dataset."
    )
    args = parser.parse_args()
    process_energy_data(args.input_file, args.output_file)
