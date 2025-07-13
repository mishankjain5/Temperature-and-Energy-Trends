# 🌡️ Energy vs Temperature Analysis

This project analyzes the relationship between monthly **energy consumption** and **temperature trends**, using reproducible data pipelines built with **Snakemake** and visualized using **matplotlib** and **seaborn**.

---
## 📁 Project Structure

```plaintext
├── data/
│   ├── merged/
│   │   └── merged_data.csv
│   ├── processed/
│   │   ├── climate_data.csv
│   │   └── energy_data.csv
│   └── raw/
│       ├── climate/
│       │   ├── month_01_raw.csv
│       │   ├── month_02_raw.csv
│       │   ├── month_03_raw.csv
│       │   ├── month_04_raw.csv
│       │   ├── month_05_raw.csv
│       │   ├── month_06_raw.csv
│       │   ├── month_07_raw.csv
│       │   ├── month_08_raw.csv
│       │   ├── month_09_raw.csv
│       │   ├── month_10_raw.csv
│       │   ├── month_11_raw.csv
│       │   └── month_12_raw.csv
│       └── energy/
│           └── time_series_60min_singleindex.csv
├── docs/
│   ├── Activity_Diagram.drawio.png
│   ├── requirements.md
│   └── Workflow_Table.png
├── logs/
│   ├── pycache/
│   ├── init.py
│   ├── .logs_cleared
│   ├── clear_logs.py
│   └── workflow_logging_config.py
├── results/
│   ├── monthly_energy_temp_dual_axis.png
│   ├── monthly_energy_vs_temp.png
│   ├── seasonal_trends.png
│   └── temp_energy_relationship.png
├── src/
│   ├── analyze_monthly_energy_vs_temp.py
│   ├── analyze_seasonal_trends.py
│   ├── analyze_temp_vs_energy.py
│   ├── fetch_climate_data.py
│   ├── merge_data.py
│   ├── process_climate_data.py
│   └── process_energy_data.py
├── tests/
│   ├── test_analyze_monthly_energy_vs_temp.py
│   ├── test_analyze_seasonal_trends.py
│   ├── test_analyze_temp_vs_energy.py
│   ├── test_fetch_climate_data.py
│   ├── test_merge_data.py
│   ├── test_process_climate_data.py
│   └── test_process_energy_data.py
├── workflow/
│   └── Snakefile
├── .gitignore
├── CONDUCT.md
├── config.yaml
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```
---

## 🎯 Purpose

- Automate climate and energy data processing.
- Compute and visualize average monthly values.
- Use dual-axis plots to compare energy (MWh) and temperature (°C).
- Log every step for transparency and reproducibility.

---

## 📊 Outputs

The final visualization is a **dual-axis plot** comparing:

- **Bar plot (left Y-axis)**: Average monthly energy consumption (MWh)
- **Line plot (right Y-axis)**: Average temperature (°C)

📍 Saved to:
    `results/monthly_energy_temp_dual_axis.png`

---

## ⚙️ Installation

Create a virtual environment and install dependencies:

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use venv\Scripts\activate
    pip install -r requirements.txt
    ```
---

## 🔧 How to Run

    ```bash
    snakemake --cores 1
    ```

Snakemake handles the following steps:

- Fetching raw data
- Processing and merging datasets
- Plotting results
- Centralized logging (`logs/workflow.log`)

---

## ✅ Coding Standards

- Follows PEP 8 for code style.
- Uses PEP 257-style docstrings.
- Modular scripts for clarity and reuse.
- Structured for Research Software Engineering (RSE) reproducibility.

---

## 🧑‍💻 Authors
Developed by [Your Name], maintained with research and reproducibility in mind.

---

## 📃 License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.