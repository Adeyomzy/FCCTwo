# Demographic Data Analyzer (FCC)

This project analyzes the UCI Adult Census dataset using Pandas to answer demographic questions required by freeCodeCamp's Data Analysis with Python certification.

Files:
- demographic_data_analyzer.py: Core analysis function `calculate_demographic_data()`.
- main.py: Simple runner to print results locally.
- test_module.py: Unit tests mirroring FCC expectations.

Requirements:
- Python 3.8+
- pandas

Setup:
1) Place `adult.data.csv` in this folder (same directory as demographic_data_analyzer.py).
	Source (UCI / freeCodeCamp mirrors) or from your FCC boilerplate.
2) Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python main.py
```

Tests:

```bash
python -m unittest -v
```

Notes:
- All percentages are rounded to one decimal place.
- If `adult.data.csv` is missing, the analyzer raises a clear error.

