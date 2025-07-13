# pylint: disable=import-error, wrong-import-position

"""Unit tests for process_energy_data.py"""

import os
import sys
from io import StringIO
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from process_energy_data import process_energy_data

def test_process_energy_data(tmp_path):
    """Test that process_energy_data computes monthly aggregates correctly."""
    csv_data = StringIO(
        "utc_timestamp,DE_load_actual_entsoe_transparency\n"
        "2020-01-01T00:00:00+00:00,1000\n"
        "2020-01-31T23:00:00+00:00,1200\n"
        "2020-02-01T00:00:00+00:00,1100\n"
        "2020-02-29T23:00:00+00:00,1300\n"
    )

    input_path = tmp_path / "input.csv"
    output_path = tmp_path / "output.csv"

    df = pd.read_csv(csv_data, parse_dates=["utc_timestamp"])
    df.to_csv(input_path, index=False)

    process_energy_data(str(input_path), str(output_path))

    result = pd.read_csv(output_path)

    assert not result.empty
    assert "monthly_energy_MWh" in result.columns
    assert "year" in result.columns
    assert "month" in result.columns
    assert result.shape[0] == 3  # 3 months due to time zone shift
