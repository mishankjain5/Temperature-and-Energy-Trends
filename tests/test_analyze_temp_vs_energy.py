# pylint: disable=import-error, wrong-import-position

"""Unit tests for analyze_temp_vs_energy.py"""

import os
import sys
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from analyze_temp_vs_energy import plot_relationship

def test_plot_relationship_creates_output(tmp_path):
    """Test that the temperature vs energy plot is created and non-empty."""
    df = pd.DataFrame({
        "temp": [1.0, 5.0, 10.0],
        "monthly_energy_MWh": [3000, 2500, 2000]
    })

    output_path = tmp_path / "temp_energy_plot.png"

    plot_relationship(df, str(output_path))

    assert output_path.exists()
    assert output_path.stat().st_size > 0
