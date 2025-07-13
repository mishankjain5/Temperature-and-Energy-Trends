#!/usr/bin/env python3

"""
analyze_temp_vs_energy.py

This script analyzes the relationship between monthly average temperature
and energy consumption using Pearson correlation and linear regression.
It visualizes the results in a regression plot.

Usage:
    python src/analyze_temp_vs_energy.py \
        --input_file data/merged/merged_data.csv \
        --output results/temp_energy_relationship.png
"""

import argparse
import logging
import os
import sys

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import pearsonr, linregress

# Allow importing from logs/
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from logs.workflow_logging_config import setup_workflow_logging


def load_data(path):
    """Load merged dataset from a CSV file.

    Args:
        path (str): Path to the input CSV file.

    Returns:
        DataFrame: Loaded data.

    Raises:
        RuntimeError: If file reading fails.
    """
    logger.info(f"Loading data from: {path}")
    try:
        return pd.read_csv(path)
    except Exception as e:
        logger.error(f"Failed to load input file: {e}")
        raise RuntimeError(f"Failed to load input file: {e}")


def plot_relationship(df, output_path):
    """Plot energy consumption vs actual temperature and save to file.

    Args:
        df (DataFrame): Data containing 'temp' and 'monthly_energy_MWh'.
        output_path (str): Path to save the output plot.

    Raises:
        ValueError: If required columns are missing.
    """
    logger.info("Validating required columns.")
    if 'temp' not in df.columns or 'monthly_energy_MWh' not in df.columns:
        raise ValueError("Required columns 'temp' or 'monthly_energy_MWh' not found.")

    logger.info("Cleaning data.")
    df = df[df['monthly_energy_MWh'] > 0].dropna()

    logger.info("Computing Pearson correlation and linear regression.")
    corr, pval = pearsonr(df['temp'], df['monthly_energy_MWh'])
    slope, intercept, r_value, _, _ = linregress(df['temp'], df['monthly_energy_MWh'])

    logger.info(f"Pearson correlation: {corr:.3f} (p={pval:.3g})")
    logger.info(f"Linear regression: y = {slope:.3f}x + {intercept:.2f} (R²={r_value**2:.3f})")

    logger.info("Generating plot.")
    plt.figure(figsize=(10, 6))
    sns.regplot(
        x='temp',
        y='monthly_energy_MWh',
        data=df,
        ci=95,
        scatter_kws={'alpha': 0.6}
    )
    plt.title("Relationship Between Monthly Temperature and Energy Consumption")
    plt.xlabel("Monthly Average Temperature (°C)")
    plt.ylabel("Monthly Energy Consumption (MWh)")
    plt.grid(True)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    logger.info(f"Plot saved to: {output_path}")


def main():
    """Parse arguments and run the analysis."""
    setup_workflow_logging()
    global logger
    logger = logging.getLogger('workflow_logger')

    parser = argparse.ArgumentParser(description="Analyze temp vs energy consumption.")
    parser.add_argument('--input_file', required=True, help="Path to merged data CSV")
    parser.add_argument('--output', required=True, help="Path to save output plot image")

    args = parser.parse_args()

    logger.info("Starting temperature vs energy analysis.")
    df = load_data(args.input_file)
    plot_relationship(df, args.output)
    logger.info("Analysis completed.")


if __name__ == "__main__":
    main()
