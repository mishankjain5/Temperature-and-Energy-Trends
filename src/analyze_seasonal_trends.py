#!/usr/bin/env python3

"""
analyze_seasonal_trends.py

Usage:
    python src/analyze_seasonal_trends.py --input_file data/merged/merged_data.csv --output results/seasonal_trends.png
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import argparse
import os

def assign_season(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Fall'

def analyze(input_path, output_path):
    df = pd.read_csv(input_path)
    df['season'] = df['month'].apply(assign_season)

    grouped = df.groupby('season').agg({
        'monthly_energy_MWh': 'mean',
        'temp': 'mean'
    }).reindex(['Winter', 'Spring', 'Summer', 'Fall'])  # to keep seasonal order

    sns.set(style="whitegrid")
    fig, ax1 = plt.subplots(figsize=(8, 6))

    color = 'tab:blue'
    ax1.bar(grouped.index, grouped['monthly_energy_MWh'], color=color, alpha=0.6, label='Energy (MWh)')
    ax1.set_ylabel('Avg Monthly Energy Consumption (MWh)', color=color)
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()
    color = 'tab:red'
    ax2.plot(grouped.index, grouped['temp'], color=color, marker='o', label='Temperature')
    ax2.set_ylabel('Avg Temperature (°C)', color=color)
    ax2.tick_params(axis='y', labelcolor=color)

    plt.title('Seasonal Trends in Energy Consumption and Temperature')
    fig.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    print(f"Plot saved to {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input_file", required=True, help="Path to merged_data.csv")
    parser.add_argument("--output", required=True, help="Output plot path (e.g., results/seasonal_trends.png)")
    args = parser.parse_args()
    analyze(args.input_file, args.output)
