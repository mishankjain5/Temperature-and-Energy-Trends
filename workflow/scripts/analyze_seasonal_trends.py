#!/usr/bin/env python3
# pylint: disable=import-error, wrong-import-position
# pylint: disable=duplicate-code

"""
analyze_seasonal_trends.py

This script reads a CSV file containing monthly energy and temperature data,
categorizes each entry by season, computes seasonal averages, and plots
seasonal trends in energy consumption and temperature.

Usage:
    python src/analyze_seasonal_trends.py 
    --input_file data/merged/merged_data.csv 
    --output results/seasonal_trends.png
"""

import argparse
import logging
import os
import sys

import matplotlib.pyplot as plt
import pandas as pd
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

def assign_season(month):
    """Return the season corresponding to the given month number.

    Args:
        month (int): Month number (1–12).

    Returns:
        str: Season name ('Winter', 'Spring', 'Summer', or 'Fall').
    """
    if month in [12, 1, 2]:
        return 'Winter'
    if month in [3, 4, 5]:
        return 'Spring'
    if month in [6, 7, 8]:
        return 'Summer'
    return 'Fall'


def analyze(input_path, output_path):
    """Analyze seasonal trends in energy and temperature and save a dual-axis plot.

    Args:
        input_path (str): Path to the input CSV file.
        output_path (str): Path to save the output plot.
    """
    logger.info("Reading input CSV: %s" , input_path)
    df = pd.read_csv(input_path)

    logger.info("Assigning seasons based on month column.")
    df['season'] = df['month'].apply(assign_season)

    logger.info("Grouping data by season.")
    grouped = df.groupby('season').agg({
        'monthly_energy_MWh': 'mean',
        'temp': 'mean'
    }).reindex(['Winter', 'Spring', 'Summer', 'Fall'])

    logger.info("Creating seasonal trends plot.")
    sns.set(style="whitegrid")
    fig, ax1 = plt.subplots(figsize=(8, 6))

    color = 'tab:blue'
    ax1.bar(grouped.index, grouped['monthly_energy_MWh'],
            color=color, alpha=0.6, label='Energy (MWh)')
    ax1.set_ylabel('Avg Monthly Energy Consumption (MWh)', color=color)
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()
    color = 'tab:red'
    ax2.plot(grouped.index, grouped['temp'],
             color=color, marker='o', label='Temperature')
    ax2.set_ylabel('Avg Temperature (°C)', color=color)
    ax2.tick_params(axis='y', labelcolor=color)

    plt.title('Seasonal Trends in Energy Consumption and Temperature')
    fig.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    logger.info("Plot saved to '%s'", output_path)


if __name__ == "__main__":
    setup_workflow_logging()
    logger = logging.getLogger('workflow_logger')

    parser = argparse.ArgumentParser(description="Analyze and plot " \
    "seasonal energy and temperature trends.")
    parser.add_argument("--input_file", required=True,
                        help="Path to merged_data.csv")
    parser.add_argument("--output", required=True,
                        help="Output plot path (e.g., results/seasonal_trends.png)")
    args = parser.parse_args()

    logger.info("Starting seasonal trend analysis.")
    analyze(args.input_file, args.output)
    logger.info("Analysis completed.")
