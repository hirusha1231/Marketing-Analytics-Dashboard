# ==============================================================================
# 01 - Data Engineering & Preprocessing
# Project : Marketing Analytics Dashboard
# Dataset : iFood Customer Personality Analysis (data/raw/ifood_df.csv)
# Output  : data/processed/ifood_cleaned.csv
# ==============================================================================

import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------------------------
# 0. SETUP & LOAD RAW DATA
# ------------------------------------------------------------------------------
# Resolve the project root folder automatically, whether this script is run
# from the main project folder or from inside the 'notebooks/' folder.
ROOT = Path.cwd()
if ROOT.name == "notebooks":
    ROOT = ROOT.parent

RAW_PATH = ROOT / "data" / "raw" / "ifood_df.csv"
OUT_PATH = ROOT / "data" / "processed" / "ifood_cleaned.csv"

# Load the raw dataset without modifying the original file
df = pd.read_csv(RAW_PATH)

# Keep a log of row counts after each step (useful for the final report)
log = {"1. Raw rows": len(df)}

print("--- Initial Dataset Inspection ---")
print(f"Initial Shape       : {df.shape}")
print(f"Total Missing Values: {df.isna().sum().sum()}")
print()

# ------------------------------------------------------------------------------
# 1. REMOVE DUPLICATE ROWS
# ------------------------------------------------------------------------------
# Duplicate rows can skew averages, totals, and campaign acceptance rates.
dup_count = df.duplicated().sum()
df = df.drop_duplicates().reset_index(drop=True)

log["2. After removing duplicates"] = len(df)
print(f"[Step 1] Removed {dup_count} duplicate rows. Remaining: {len(df)}")

# ------------------------------------------------------------------------------
# 2. FIX NEGATIVE ANOMALIES
# ------------------------------------------------------------------------------
# Numeric columns like Income, spending, purchases, and age cannot be negative.
num_cols = df.select_dtypes(include="number").columns
neg_counts = (df[num_cols] < 0).sum()

if (neg_counts > 0).any():
    print("[Step 2] Negative values found in:")
    print(neg_counts[neg_counts > 0])
else:
    print("[Step 2] No negative values found.")

# Drop any row that contains at least one negative value
neg_mask = (df[num_cols] < 0).any(axis=1)
df = df[~neg_mask].reset_index(drop=True)

log["3. After removing negative anomalies"] = len(df)
print(f"[Step 2] Dropped {neg_mask.sum()} rows with negative values. Remaining: {len(df)}")

# ------------------------------------------------------------------------------
# 3. DROP ZERO-VARIANCE COLUMNS
# ------------------------------------------------------------------------------
# Columns that have only 1 unique value (e.g., Z_CostContact, Z_Revenue)
# carry zero useful information for analytics or dashboard visuals.
zero_var_cols = [col for col in df.columns if df[col].nunique() == 1]
df = df.drop(columns=zero_var_cols)

print(f"[Step 3] Dropped zero-variance columns: {zero_var_cols}")
print(f"         Columns remaining: {df.shape[1]}")

# ------------------------------------------------------------------------------
# 4. RECONSTRUCT CATEGORICAL COLUMNS (Marital_Status & Education_Level)
# ------------------------------------------------------------------------------
# The raw dataset stores these as separate 0/1 (one-hot encoded) columns.
# Combining them back into single readable columns makes dashboard slicers clean.
marital_cols = [col for col in df.columns if col.startswith("marital_")]
edu_cols = [col for col in df.columns if col.startswith("education_")]

# Check for inconsistent rows where the one-hot flags do not sum to exactly 1
inconsistent_mask = (df[marital_cols].sum(axis=1) != 1) | (df[edu_cols].sum(axis=1) != 1)
df = df[~inconsistent_mask].reset_index(drop=True)

# Pick the active column name and remove the prefix ('marital_' / 'education_')
df["Marital_Status"] = df[marital_cols].idxmax(axis=1).str.replace("marital_", "", regex=False)
df["Education_Level"] = df[edu_cols].idxmax(axis=1).str.replace("education_", "", regex=False)

# Drop the original one-hot encoded columns to keep the dataset tidy
df = df.drop(columns=marital_cols + edu_cols)

log["4. After one-hot reconstruction"] = len(df)
print(f"[Step 4] Dropped {inconsistent_mask.sum()} inconsistent rows.")
print("         Created 'Marital_Status' and 'Education_Level' columns.")

# ------------------------------------------------------------------------------
# 5. VERIFY EXISTING AGGREGATE COLUMNS
# ------------------------------------------------------------------------------
# Confirm whether MntTotal includes Gold products and verify AcceptedCmpOverall.
mnt_cols = [
    "MntWines", "MntFruits", "MntMeatProducts",
    "MntFishProducts", "MntSweetProducts", "MntGoldProds"
]
cmp_cols = [f"AcceptedCmp{i}" for i in range(1, 6)]

mismatch_no_gold = (df[mnt_cols[:-1]].sum(axis=1) != df["MntTotal"]).sum()
mismatch_with_gold = (df[mnt_cols].sum(axis=1) != df["MntTotal"]).sum()
cmp_mismatch = (df[cmp_cols].sum(axis=1) != df["AcceptedCmpOverall"]).sum()

print("[Step 5] Aggregate column verification:")
print(f"         MntTotal mismatches (excluding Gold): {mismatch_no_gold}")
print(f"         MntTotal mismatches (including Gold): {mismatch_with_gold}")
print(f"         AcceptedCmpOverall mismatches (Cmp 1-5): {cmp_mismatch}")

# ------------------------------------------------------------------------------
# 6. FEATURE ENGINEERING (KPI & DASHBOARD FILTER COLUMNS)
# ------------------------------------------------------------------------------
# 6.1 Unique Customer ID for tracking in tables and RFM segmentation
df.insert(0, "Customer_ID", [f"CUST_{i:04d}" for i in range(1, len(df) + 1)])

# 6.2 Total purchases across direct channels (Web + Catalog + Store)
df["Total_Purchases"] = (
    df["NumWebPurchases"] + df["NumCatalogPurchases"] + df["NumStorePurchases"]
)

# 6.3 Total campaigns accepted including the most recent campaign ('Response')
df["Total_Campaigns_Accepted"] = df[cmp_cols + ["Response"]].sum(axis=1)

# 6.4 Average Order Value (AOV): spending per purchase (avoid divide-by-zero)
df["Avg_Order_Value"] = np.where(
    df["Total_Purchases"] > 0,
    (df["MntTotal"] / df["Total_Purchases"]).round(2),
    0.0
)

# 6.5 Deal Dependency: proportion of purchases made with a discount
df["Deal_Dependency"] = np.where(
    df["Total_Purchases"] > 0,
    (df["NumDealsPurchases"] / df["Total_Purchases"]).round(4),
    0.0
)

# 6.6 Web Visit-to-Purchase Conversion Rate (avoid divide-by-zero)
df["Web_Conversion"] = np.where(
    df["NumWebVisitsMonth"] > 0,
    (df["NumWebPurchases"] / df["NumWebVisitsMonth"]).round(4),
    0.0
)

# 6.7 Household children summary
df["Total_Children"] = df["Kidhome"] + df["Teenhome"]

# 6.8 Age Groups for clean dashboard filtering (right=False puts age 30 in 30-44)
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 30, 45, 60, 120],
    labels=["<30", "30-44", "45-59", "60+"],
    right=False
)

# 6.9 Income Quartiles for clean dashboard filtering
df["Income_Group"] = pd.qcut(
    df["Income"],
    q=4,
    labels=["Low", "Mid", "Upper-Mid", "High"],
    duplicates="drop"
)

log["5. Final cleaned rows"] = len(df)
print("[Step 6] Added KPI and dashboard filter columns successfully.")

# ------------------------------------------------------------------------------
# 7. FINAL QUALITY CHECKS & EXPORT CLEANED CSV
# ------------------------------------------------------------------------------
print("\n--- Final Data Quality Checks ---")
print(f"Missing Values : {df.isna().sum().sum()}")
print(f"Duplicate Rows : {df.duplicated().sum()}")
print(f"Negative Values: {(df.select_dtypes(include='number') < 0).sum().sum()}")

print("\n--- Row Count Summary (For Report) ---")
print(pd.Series(log).to_string())

# Ensure output folder exists and save the cleaned dataset
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT_PATH, index=False)

print(f"\nSUCCESS: Saved cleaned dataset to '{OUT_PATH}'")
print(f"Final Shape: {df.shape}")