# pylint: disable=import-error, wrong-import-position

"""Unit tests for analyze_monthly_energy_vs_temp.py"""

import os
import sys
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from analyze_monthly_energy_vs_temp import load_and_summarize, plot_energy_vs_temp

def test_load_and_summarize_returns_monthly_averages(tmp_path):
    """Test that load_and_summarize correctly computes monthly averages."""
    df = pd.DataFrame({
        "month": [1, 1, 2],
        "monthly_energy_MWh": [100, 200, 300],
        "temp": [1.0, 2.0, 3.0]
    })

    input_path = tmp_path / "merged_data.csv"
    df.to_csv(input_path, index=False)

    summary = load_and_summarize(str(input_path))
    assert "monthly_energy_MWh" in summary.columns
    assert "temp" in summary.columns
    assert summary.shape[0] == 2


def test_plot_energy_vs_temp_creates_output(tmp_path):
    """Test that the plot is created and non-empty."""
    summary_df = pd.DataFrame({
        "month": [1, 2],
        "monthly_energy_MWh": [150, 300],
        "temp": [1.5, 3.0]
    })

    output_path = tmp_path / "energy_temp_plot.png"
    plot_energy_vs_temp(summary_df, str(output_path))

    assert output_path.exists()
    assert output_path.stat().st_size > 0
