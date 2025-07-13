# pylint: disable=import-error, wrong-import-position

"""Unit tests for fetch_climate_data.py"""

import os
import sys
from unittest.mock import patch
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from fetch_climate_data import fetch_climate_data

@patch("pandas.read_csv")
def test_fetch_climate_data_mocked(mock_read_csv, tmp_path):
    """Test that fetch_climate_data saves 12 monthly files using mocked input."""
    mock_data = pd.DataFrame({
        "Jahr": [2020],
        "Deutschland": [2.5]
    })
    mock_read_csv.return_value = mock_data

    output_dir = tmp_path / "mock_output"
    output_dir.mkdir()

    fetch_climate_data(str(output_dir))

    created_files = list(output_dir.glob("month_*.csv"))
    assert len(created_files) == 12
    for file in created_files:
        assert file.exists()
