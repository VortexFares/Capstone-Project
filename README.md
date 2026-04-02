# Ames Housing Data Analysis Pipeline

A complete data analysis pipeline built on the **Ames Housing dataset** (2,930 residential property sales in Ames, Iowa, 2006–2010). The project covers data cleaning, feature engineering, exploratory data analysis, and math fundamentals.

## Project Structure

```
├── raw/                        # Original dataset
│   └── AmesHousing.csv
├── cleaned/                    # Processed data & charts
│   ├── AmesHousing_cleaned.csv
│   ├── AmesHousing_features.csv
│   └── *.png
├── 01_cleaning.ipynb           # Phase 1: Data Cleaning
├── 02_features.ipynb           # Phase 2: Feature Engineering
├── 03_eda.ipynb                # Phase 3A: Exploratory Data Analysis
├── 04_math.ipynb               # Phase 3B: Math Basics
├── report.md                   # Full written report
├── _generate_report_pdf.py     # Script to generate PDF report
└── requirements.txt            # Python dependencies
```

## Pipeline Phases

### Phase 1 — Data Cleaning
- Domain-driven missing value imputation
- Outlier capping at the 99th percentile
- Data type corrections and validation

### Phase 2 — Feature Engineering
- One-hot encoding (Neighborhood, Building Type)
- Ordinal encoding (Kitchen Quality)
- Scaling (StandardScaler for living area & lot size)
- Domain features: Price Per SqFt, Total SF, Qual Area
- Log transformation of SalePrice

### Phase 3 — EDA & Math Basics
- Correlation analysis and heatmaps
- Distribution and scatter plots
- Manual mean/std and standardization
- Cosine similarity and conditional probability

## Key Findings

- **Overall Quality** is the strongest predictor of sale price (r ≈ 0.80)
- Size and quality **interact multiplicatively** — large, high-quality homes command outsized premiums
- Pre-1940 homes hold value better than mid-century construction (U-shaped era pattern)

## Setup

```bash
pip install -r requirements.txt
```

## Generate PDF Report

```bash
python _generate_report_pdf.py
```
