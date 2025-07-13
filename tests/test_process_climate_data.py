# pylint: disable=import-error, wrong-import-position

"""Unit tests for process_climate_data.py"""

import os
import sys
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from process_climate_data import process_climate_data

def test_process_climate_data(tmp_path):
    """Test that process_climate_data correctly parses and adds year/month."""
    input_dir = tmp_path / "climate_raw"
    input_dir.mkdir()

    file_path = input_dir / "month_01_raw.csv"
    df = pd.DataFrame({
        "Jahr": [2020, 2021],
        "Deutschland": [-1.2, 0.5]
    })
    df.to_csv(file_path, index=False)

    output_file = tmp_path / "climate_cleaned.csv"
    process_climate_data(str(input_dir), str(output_file))

    result = pd.read_csv(output_file)
    assert not result.empty
    assert result.shape[0] == 2
    assert "year" in result.columns
    assert "month" in result.columns
    assert result["month"].iloc[0] == 1
