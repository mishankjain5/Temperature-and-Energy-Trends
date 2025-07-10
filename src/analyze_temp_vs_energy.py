#!/usr/bin/env python3

"""
analyze_temp_vs_energy.py

Analyze the relationship between actual monthly temperature and energy consumption.

Usage:
    python src/analyze_temp_vs_energy.py \
        --input_file data/merged/merged_data.csv \
        --output results/temp_energy_relationship.png
"""

import argparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, linregress
import os

def load_data(path):
    """Load merged dataset from CSV."""
    try:
        return pd.read_csv(path)
    except Exception as e:
        raise RuntimeError(f"Failed to load input file: {e}")

def plot_relationship(df, output_path):
    """
    Plot energy consumption vs actual temperature.

    Args:
        df (DataFrame): Must contain 'temp' and 'monthly_energy_MWh'.
        output_path (str): File path to save plot.
    """
    if 'temp' not in df.columns or 'monthly_energy_MWh' not in df.columns:
        raise ValueError("Required columns 'temp' or 'monthly_energy_MWh' not found.")

    # Drop any missing or zero-energy rows
    df = df[df['monthly_energy_MWh'] > 0].dropna()

    # Compute statistics
    corr, pval = pearsonr(df['temp'], df['monthly_energy_MWh'])
    slope, intercept, r_value, _, _ = linregress(df['temp'], df['monthly_energy_MWh'])

    print(f"Pearson correlation: {corr:.3f} (p={pval:.3g})")
    print(f"Linear regression: y = {slope:.3f}x + {intercept:.2f} (R²={r_value**2:.3f})")

    # Plot
    plt.figure(figsize=(10, 6))
    sns.regplot(x='temp', y='monthly_energy_MWh', data=df, ci=95, scatter_kws={'alpha': 0.6})
    plt.title("Relationship Between Monthly Temperature and Energy Consumption")
    plt.xlabel("Monthly Average Temperature (°C)")
    plt.ylabel("Monthly Energy Consumption (MWh)")
    plt.grid(True)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Plot saved to: {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Analyze temp vs energy consumption.")
    parser.add_argument('--input_file', required=True, help="Path to merged data CSV")
    parser.add_argument('--output', required=True, help="Path to save output plot image")

    args = parser.parse_args()
    df = load_data(args.input_file)
    plot_relationship(df, args.output)

if __name__ == "__main__":
    main()
