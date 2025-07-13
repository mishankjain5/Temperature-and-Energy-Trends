# pylint: disable=import-error, wrong-import-position

"""Unit tests for analyze_seasonal_trends.py"""

import os
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from analyze_seasonal_trends import analyze

def test_analyze_seasonal_trends_creates_plot(tmp_path):
    """Test that the seasonal trends plot is created and non-empty."""
    df = pd.DataFrame({
        "month": [1, 4, 7, 10],
        "monthly_energy_MWh": [3000, 2500, 2000, 2700],
        "temp": [-2.0, 10.0, 20.0, 12.0]
    })

    input_path = tmp_path / "seasonal_input.csv"
    df.to_csv(input_path, index=False)

    output_path = tmp_path / "seasonal_trends.png"
    analyze(str(input_path), str(output_path))

    assert output_path.exists()
    assert output_path.stat().st_size > 0
