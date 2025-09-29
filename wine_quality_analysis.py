# ============================
# wine_quality_analysis.py
# Data Analysis: Wine Quality Dataset (Red or White)
# Using Pandas, Matplotlib, Seaborn
# ============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# Config: Choose wine type ("red" or "white")
# ----------------------------
wine_type = "red"   # change to "white" if you want to analyze white wine

# ----------------------------
# Task 1: Load and Explore Dataset
# ----------------------------
try:
    # URLs from UCI
    urls = {
        "red": "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv",
        "white": "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-white.csv"
    }
    
    if wine_type not in urls:
        raise ValueError("Invalid wine_type. Choose 'red' or 'white'.")
    
    # Load dataset
    df = pd.read_csv(urls[wine_type], sep=";")
    print(f"✅ {wine_type.capitalize()} Wine dataset loaded successfully from UCI!\n")
    
    # Display first rows
    print("First 5 rows of the dataset:")
    print(df.head())
    
    # Dataset info
    print("\nDataset Info:")
    print(df.info())
    
    # Check missing values
    print("\nMissing Values per Column:")
    print(df.isnull().sum())
    
    # Clean dataset if needed
    if df.isnull().sum().any():
        df = df.fillna(df.mean(numeric_only=True))
        print("\nMissing values filled with column means.")

except Exception as e:
    print(f"❌ An error occurred while loading dataset: {e}")
    exit()

# ----------------------------
# Task 2: Basic Data Analysis
# ----------------------------

print("\nSummary Statistics of numerical columns:")
print(df.describe())

# Grouping example: average alcohol per wine quality rating
grouped = df.groupby("quality")["alcohol"].mean()
print("\nAverage Alcohol Content per Wine Quality Rating:")
print(grouped)

print("\nObservation: Higher-quality wines generally have higher alcohol content.")

# ----------------------------
# Task 3: Data Visualization
# ----------------------------

# 1. Line Chart – alcohol content trend across samples
plt.figure(figsize=(8,5))
plt.plot(df.index, df["alcohol"], label="Alcohol Content", color="red" if wine_type=="red" else "green")
plt.title(f"Alcohol Content Across {wine_type.capitalize()} Wine Samples")
plt.xlabel("Sample Index")
plt.ylabel("Alcohol (%)")
plt.legend()
plt.tight_layout()
plt.show()

# 2. Bar Chart – average alcohol per quality rating
plt.figure(figsize=(8,5))
sns.barplot(x="quality", y="alcohol", data=df, estimator="mean", palette="viridis")
plt.title(f"Average Alcohol Content per Quality Rating ({wine_type.capitalize()} Wine)")
plt.xlabel("Wine Quality")
plt.ylabel("Average Alcohol (%)")
plt.tight_layout()
plt.show()

# 3. Histogram – distribution of residual sugar
plt.figure(figsize=(8,5))
plt.hist(df["residual sugar"], bins=20, color="skyblue", edgecolor="black")
plt.title(f"Histogram of Residual Sugar ({wine_type.capitalize()} Wine)")
plt.xlabel("Residual Sugar (g/dm³)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 4. Scatter Plot – relationship between alcohol and quality
plt.figure(figsize=(8,5))
sns.scatterplot(x="alcohol", y="quality", data=df, hue="quality", palette="coolwarm")
plt.title(f"Scatter Plot: Alcohol vs Quality ({wine_type.capitalize()} Wine)")
plt.xlabel("Alcohol (%)")
plt.ylabel("Quality Rating")
plt.legend(title="Quality")
plt.tight_layout()
plt.show()

# ----------------------------
# Findings / Observations
# ----------------------------
print("\nFindings:")
print(f"- {wine_type.capitalize()} wine dataset analyzed successfully.")
print("- Higher quality wines generally have higher alcohol levels.")
print("- Residual sugar distribution differs between red and white wines (white wines tend to have higher residual sugar).")
print("- Scatter plot shows alcohol positively correlates with quality, though not perfectly.")
print("- Quality ratings cluster around 5–6 (average wines are most common).")
