# Data Analysis Pipeline Report — Ames Housing Dataset

**Author:** Fares  
**Date:** April 2026  
**Dataset:** Ames Housing (2,930 residential property sales in Ames, Iowa, 2006–2010)

---

## 1. Introduction

This report documents the construction and findings of a complete data analysis pipeline 
built on the Ames Housing dataset, originally compiled by Dean De Cock. The dataset 
contains 2,930 observations and 82 variables describing nearly every aspect of residential 
homes in Ames, Iowa — from lot dimensions and construction materials to garage capacity 
and sale conditions.

**Questions Addressed:**
1. Which features most strongly predict sale price?
2. How do quality ratings, home size, and construction era interact to influence price?
3. Can we quantify the premium buyers pay for high-quality versus low-quality homes?
4. What is the mathematical relationship between feature vectors of extreme-price homes?

The pipeline is divided into three phases: Data Cleaning, Feature Engineering, and 
Exploratory Data Analysis with Math Basics.

---

## 2. Data Cleaning Summary

**Notebook:** `01_cleaning.ipynb`

### Problems Found

| Issue | Details | Resolution |
|-------|---------|------------|
| **Wrong data types** | `MS SubClass` stored as int (actually a categorical code); `Yr Sold` stored as int (actually a calendar identifier) | Converted both to string/object type |
| **Missing values** | 27 columns had missing data. Most severe: `Pool QC` (99.6%), `Misc Feature` (96.4%), `Alley` (93.2%), `Fence` (80.5%) | Domain-driven imputation (see below) |
| **Duplicates** | 0 duplicate rows found | No action needed |
| **Outliers** | `SalePrice` had extreme values up to $755,000 (99th percentile: ~$460K) | Capped at the 99th percentile value |
| **Irrelevant columns** | `Order` and `PID` are row identifiers | Dropped both columns |

### Missing-Value Imputation Strategy

Rather than blindly dropping rows or using global means, we applied **domain knowledge**:

- **"None" for absent features**: Columns like `Pool QC`, `Alley`, `Fence`, `Garage Type`, 
  and `Bsmt Qual` are missing because the house lacks that feature entirely (no pool, no 
  alley, no garage, no basement). We filled these with the string `"None"`.
- **Zero for absent numeric features**: `Garage Area`, `Garage Cars`, `Mas Vnr Area`, 
  and all basement square footage columns were filled with 0 for the same reason.
- **Neighborhood median for `Lot Frontage`**: Since lot frontage varies strongly by 
  neighborhood, we imputed missing values using each neighborhood's median — a more 
  accurate estimate than the global median.
- **Mode for `Electrical`**: Only 1 value was missing; we used the most common type (`SBrkr`).

### Validation

Three checks confirmed data quality:
1. ✅ No null values in key columns (`SalePrice`, `Gr Liv Area`, `Overall Qual`, etc.)
2. ✅ All `SalePrice` values are positive
3. ✅ Correct column count (80 after dropping 2 identifiers)

**Output:** `cleaned/AmesHousing_cleaned.csv` (2,930 rows × 80 columns)

---

## 3. Feature Engineering Summary

**Notebook:** `02_features.ipynb`

### New Features Created

| Feature | Type | Rationale |
|---------|------|-----------|
| **One-Hot: Neighborhood** (27 dummies) | Encoding | Location is a primary price driver; one-hot encoding preserves all neighborhood identity without implying order |
| **One-Hot: Bldg Type** (4 dummies) | Encoding | Building type (single-family, duplex, townhouse) affects price independently |
| **Kitchen Qual Encoded** (1→5) | Ordinal | Kitchen quality has a natural ordering (Poor → Excellent) that ordinal encoding preserves |
| **Gr Liv Area Scaled** | Scaling | StandardScaler normalization (mean=0, std=1) for ML compatibility |
| **Lot Area Scaled** | Scaling | Same scaling treatment for lot size |
| **Price Per SqFt** | Domain | Normalizes price by size — reveals which homes are expensive *for their size* (quality/location signal) |
| **Total SF** | Domain | Combines basement + above-ground area into total livable space — what buyers actually care about |
| **Qual Area** | Interaction | `Overall Qual × Gr Liv Area` — captures the non-linear premium of large, high-quality homes |
| **SalePrice Log** | Transformation | Log-transform reduces right skewness from ~1.2 to ~0.1, normalizing the target distribution |
| **Year Built Era** | Binning | Groups construction years into meaningful eras (Pre-1940, 1940–1959, etc.) to capture decade-level trends |

### Redundancy Removal

We identified highly correlated feature pairs (|r| > 0.95) and dropped redundant ones 
while protecting key analysis columns. This reduces multicollinearity without losing 
predictive information.

**Output:** `cleaned/AmesHousing_features.csv`

---

## 4. Key Findings

**Notebook:** `03_eda.ipynb`

### Finding 1: Overall Quality is the Strongest Price Predictor

The correlation analysis revealed that `Overall Qual` (r ≈ 0.80) and our engineered 
`Qual Area` feature are the strongest predictors of sale price. A one-step increase 
in quality (on a 1–10 scale) increases the average sale price by $20,000–$40,000, 
with the effect **accelerating** at higher quality levels.

Quality 10 homes averaged approximately **4–5× the price** of quality 3–4 homes, 
confirming that premium construction commands outsized premiums.

### Finding 2: Size and Quality Interact Non-Linearly

The multi-dimensional scatter plot revealed that living area and quality **interact 
multiplicatively**: a large home with high quality is worth far more than the sum of 
a "large bonus" and a "quality bonus" separately. This validates our `Qual Area` 
interaction feature, which achieved one of the highest correlations with sale price.

### Finding 3: Construction Era Matters — But Not Linearly

Newer homes (2000+) commanded significantly higher prices, but pre-1940 homes held 
value surprisingly well compared to mid-century (1940–1979) construction. This U-shaped 
pattern suggests that historic charm and established neighborhoods create a price floor 
for the oldest homes.

### Best Chart: Correlation Heatmap

The correlation heatmap below shows the top 10 features most correlated with SalePrice:

![Correlation Heatmap](cleaned/heatmap.png)

The heatmap reveals clear clusters of related features (size-related, quality-related, 
garage-related) and confirms that our engineered features capture strong price signals.

---

## 5. Math Basics Highlights

**Notebook:** `04_math.ipynb`

- **Manual Mean/Std**: Computed using only NumPy operations — results matched built-in 
  functions to floating-point precision.
- **Manual Standardization**: Broadcasting-based z-score computation matched `StandardScaler` 
  output closely (max difference ~10⁻³ due to population vs. sample std).
- **Cosine Similarity**: The feature vectors of the highest and lowest-priced homes showed 
  moderate similarity, indicating they differ significantly in feature proportions, not 
  just magnitude.
- **Conditional Probability**: ~90%+ of high-quality homes (Qual ≥ 7) sell above the 
  median price, confirming quality as a reliable price indicator.

---

## 6. Next Steps

Given more time, the following extensions would strengthen the analysis:

1. **Predictive Modeling**: Train regression models (Linear Regression, Random Forest, 
   XGBoost) using the engineered features to predict sale price. The feature engineering 
   groundwork is complete.

2. **Cross-Validation**: Implement k-fold cross-validation to assess model generalization 
   and avoid overfitting on this relatively small dataset.

3. **Neighborhood Deep-Dive**: Analyze price trends at the neighborhood level to identify 
   micro-market dynamics (gentrification, decline, stability).

4. **Temporal Analysis**: Explore how prices changed across the 2006–2010 period 
   (spanning the financial crisis) to understand macroeconomic impacts.

5. **Feature Selection**: Apply techniques like Lasso regularization or recursive feature 
   elimination to identify the optimal feature subset for prediction.

6. **Missing Value Sensitivity**: Test whether alternative imputation methods (KNN, 
   iterative imputation) improve model performance compared to our domain-driven approach.

---

## Appendix: Project Structure

```
Capstone Project/
├── raw/
│   └── AmesHousing.csv              # Original dataset
├── cleaned/
│   ├── AmesHousing_cleaned.csv      # Output from Phase 1
│   ├── AmesHousing_features.csv     # Output from Phase 2
│   └── *.png                        # Charts from EDA
├── 01_cleaning.ipynb                # Phase 1: Data Cleaning
├── 02_features.ipynb                # Phase 2: Feature Engineering
├── 03_eda.ipynb                     # Phase 3A: EDA
├── 04_math.ipynb                    # Phase 3B: Math Basics
├── report.md                        # This report
└── requirements.txt                 # Python dependencies
```
