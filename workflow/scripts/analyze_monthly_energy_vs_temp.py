#!/usr/bin/env python3
# pylint: disable=import-error, wrong-import-position
# pylint: disable=duplicate-code

"""
Generate a dual-axis chart of average monthly energy consumption and
temperature. Saves the output plot as a PNG image.
"""

import os
import sys
import argparse
import logging

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Configure import path for logging setup ---
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(script_dir, "..", ".."))

if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Import logging setup from logs/
from logs.workflow_logging_config import setup_workflow_logging

# Set up logger
logger = logging.getLogger(__name__)


def load_and_summarize(input_path):
    """
    Load the merged data CSV and compute monthly averages.

    Args:
        input_path (str): Path to the input CSV file.

    Returns:
        pd.DataFrame: Summary with monthly averages of energy and temperature.
    """
    logger.info("Loading data from: %s", input_path)
    df = pd.read_csv(input_path)

    logger.info("Calculating monthly averages.")
    summary = df.groupby('month', as_index=False).agg({
        'monthly_energy_MWh': 'mean',
        'temp': 'mean'
    })

    return summary


def plot_energy_vs_temp(summary_df, output_path):
    """
    Generate a dual-axis bar and line plot.

    Args:
        summary_df (pd.DataFrame): Dataframe with monthly energy and temperature.
        output_path (str): Path to save the resulting PNG image.
    """
    logger.info("Generating plot and saving to: %s", output_path)

    _, ax1 = plt.subplots(figsize=(10, 6))

    sns.barplot(
        x='month',
        y='monthly_energy_MWh',
        data=summary_df,
        ax=ax1,
        color='lightblue'
    )
    ax1.set_ylabel('Average Monthly Energy (MWh)', color='blue')
    ax1.set_xlabel('Month')
    ax1.tick_params(axis='y', labelcolor='blue')

    ax2 = ax1.twinx()
    sns.lineplot(
        x='month',
        y='temp',
        data=summary_df,
        ax=ax2,
        color='red',
        marker='o'
    )
    ax2.set_ylabel('Average Temperature (°C)', color='red')
    ax2.tick_params(axis='y', labelcolor='red')

    plt.title('Average Monthly Energy vs Temperature')
    plt.tight_layout()
    plt.savefig(output_path)

    logger.info("Plot saved to: %s", output_path)


def main():
    """
    Parse arguments and run the plotting pipeline.
    """
    parser = argparse.ArgumentParser(
        description="Plot energy vs. temperature trends."
    )
    parser.add_argument(
        "--input_file",
        type=str,
        required=True,
        help="Path to the merged input CSV file."
    )
    parser.add_argument(
        "--output",
        type=str,
        required=True,
        help="Path to save the output PNG plot."
    )
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    logger.info(
        "Ensured output directory '%s' exists.",
        os.path.dirname(args.output)
    )

    summary = load_and_summarize(args.input_file)
    plot_energy_vs_temp(summary, args.output)


if __name__ == "__main__":
    setup_workflow_logging()
    logger.info("Starting analyze_monthly_energy_vs_temp.py script.")
    main()
    logger.info("Finished analyze_monthly_energy_vs_temp.py script.")
