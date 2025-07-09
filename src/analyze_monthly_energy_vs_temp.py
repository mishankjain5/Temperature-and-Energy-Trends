"""
Script to plot average monthly energy consumption and temperature
on a dual-axis chart. Output is saved to 
'results/monthly_energy_temp_dual_axis.png'.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_and_summarize(input_path):
    """
    Load merged data and compute monthly averages.
    """
    df = pd.read_csv(input_path)

    summary = df.groupby('month', as_index=False).agg({
        'monthly_energy_MWh': 'mean',
        'temp': 'mean'
    })

    return summary


def plot_energy_vs_temp(summary_df, output_path):
    """
    Create a dual-axis bar (energy) + line (temperature) plot.
    """
    fig, ax1 = plt.subplots(figsize=(10, 6))

    # Bar plot for energy usage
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

    # Line plot for temperature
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
    print(f"✔ Plot saved to {output_path}")


def main():
    """
    Main function to coordinate loading, processing, and plotting.
    """
    input_csv = "data/merged/merged_data.csv"
    output_plot = "results/monthly_energy_temp_dual_axis.png"

    os.makedirs("results", exist_ok=True)

    summary = load_and_summarize(input_csv)
    plot_energy_vs_temp(summary, output_plot)


if __name__ == "__main__":
    main()
