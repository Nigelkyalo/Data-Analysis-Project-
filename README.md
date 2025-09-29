# Wine Quality Analysis

This project analyzes the Wine Quality dataset (Red and White wines) from the UCI Machine Learning Repository using Python, Pandas, Matplotlib, and Seaborn.

## Features
- Loads either red or white wine dataset from UCI
- Explores and cleans the data
- Performs basic statistical analysis
- Visualizes key features and relationships
- Summarizes findings

## Usage
1. **Requirements:**
   - Python 3.x
   - pandas
   - matplotlib
   - seaborn

   Install dependencies:
   ```bash
   pip install pandas matplotlib seaborn
   ```

2. **Run the script:**
   - Open `wine_quality_analysis.py`
   - Set `wine_type = "red"` or `wine_type = "white"` at the top of the script
   - Run:
   ```bash
   python wine_quality_analysis.py
   ```

## What the Script Does
- Loads the selected wine dataset from UCI
- Displays first rows, info, and missing values
- Fills missing values with column means (if any)
- Shows summary statistics
- Groups and displays average alcohol content per wine quality rating
- Plots:
  - Alcohol content trend (line chart)
  - Average alcohol per quality rating (bar chart)
  - Residual sugar distribution (histogram)
  - Alcohol vs quality (scatter plot)
- Prints key findings

## Data Source
- [UCI Wine Quality Dataset](https://archive.ics.uci.edu/ml/datasets/Wine+Quality)

## Example Findings
- Higher quality wines generally have higher alcohol levels
- Residual sugar distribution differs between red and white wines
- Alcohol positively correlates with quality
- Most wines are rated 5–6 (average quality)

## License
This project is for educational purposes using open data from UCI.
