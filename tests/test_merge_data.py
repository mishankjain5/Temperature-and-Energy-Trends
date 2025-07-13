# pylint: disable=import-error, wrong-import-position

"""Unit tests for merge_data.py"""

import os
import sys
import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from merge_data import merge_data

def test_merge_data_on_year_and_month():
    """Test that merge_data correctly merges on year and month."""
    climate_df = pd.DataFrame({
        "year": [2020, 2021],
        "month": [1, 2],
        "temp": [2.1, 3.5]
    })

    energy_df = pd.DataFrame({
        "year": [2020, 2021],
        "month": [1, 2],
        "monthly_energy_MWh": [1000, 1100]
    })

    merged_df = merge_data(climate_df, energy_df)

    assert not merged_df.empty, "Merged dataframe is empty"
    assert "temp" in merged_df.columns, "Missing 'temp' column in merged data"
    assert "monthly_energy_MWh" in merged_df.columns, "Missing 'monthly_energy_MWh' column"
    assert len(merged_df) == 2, "Expected 2 rows in merged data"
    assert merged_df["year"].tolist() == [2020, 2021], "Year values mismatch"
