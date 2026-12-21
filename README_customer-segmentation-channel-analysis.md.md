# Customer Segmentation & Channel Analysis

**Marketing Analytics Dashboard — Part 3**  
**Dataset:** iFood Customer Personality Analysis  
**Sub-deadline:** December 25, 2026

## Overview

This module uses 2,018 cleaned customer records to identify purchasing behaviour segments, compare Web, Catalog and In-Store channels, and generate actionable marketing insights and dashboard-ready outputs.

| Responsibility | Notebook |
|---|---|
| Member 1 — Customer Segmentation | [04_Customer_Segmentation.ipynb](notebooks/04_Customer_Segmentation.ipynb) |
| Member 2 — Channel Analysis | [05_Channel_Analysis.ipynb](notebooks/05_Channel_Analysis.ipynb) |

## 1. Customer Segmentation

### Methodology

- Use `data/processed/ifood_cleaned.csv` as the input dataset.
- Construct RFM features: **Recency** (days since last purchase), **Frequency** (Web + Catalog + In-Store purchases), and **Monetary** (total spending across all six product categories, including Gold).
- Standardize RFM features using `StandardScaler` and evaluate K-Means cluster counts from 2 to 8 using inertia (Elbow Method) and Silhouette Scores.
- Select four clusters for actionable marketing profiles. Although two clusters achieved the highest Silhouette Score (0.436), four clusters (0.392) offer more detailed business segmentation.
- Profile and name segments based on their RFM characteristics, visualize them using PCA, and export customer-level labels.

### Segment profiles

| Segment | Customers | Avg. recency (days) | Avg. purchases | Avg. spending | Spending share |
|---|---:|---:|---:|---:|---:|
| High-Value Active | 426 | 22.87 | 19.70 | 1,190.44 | 41.33% |
| High-Value At Risk | 469 | 73.32 | 19.19 | 1,175.62 | 44.93% |
| Low-Value Active | 559 | 23.65 | 7.15 | 154.60 | 7.04% |
| Low-Value Inactive | 564 | 73.31 | 7.01 | 145.61 | 6.69% |

![Customer segment distribution](reports/figures/segmentation_distribution.png)

### Key insights and recommendations

The two high-value segments account for approximately **86.26% of recorded spending**. Prioritize loyalty rewards for High-Value Active customers and test personalized win-back campaigns for High-Value At Risk customers. Consider affordable bundles for Low-Value Active customers and low-cost reactivation campaigns for Low-Value Inactive customers.

Further details: [Segmentation insights](reports/segmentation_insights.md) and [segment profiles](reports/tables/customer_segment_profiles.csv).

## 2. Channel Analysis

### Methodology

- Compare Web, Catalog and In-Store purchasing volumes, purchase shares, customer penetration and average purchases per customer.
- Calculate the Web Visit-to-Purchase Ratio (Proxy), excluding customers with zero monthly web visits.
- Compare purchasing behaviour across age, income, household children and customer segments using per-customer averages.
- Integrate the segmentation output using `Customer_ID`.

### Channel performance

| Channel | Purchases | Purchase share | Customer penetration | Avg. purchases per customer |
|---|---:|---:|---:|---:|
| Web | 8,268 | 32.62% | 98.12% | 4.10 |
| Catalog | 5,344 | 21.08% | 74.28% | 2.65 |
| In-Store | 11,735 | 46.30% | 99.55% | 5.82 |

**Total direct purchases:** 25,347  
**Web Visit-to-Purchase Ratio (Proxy):** 76.63% (8,257 eligible web purchases / 10,775 monthly visits × 100).

![Channel comparison](reports/figures/channel_comparison.png)

### Key insights and recommendations

- In-Store leads in purchase volume and customer reach, and has the highest average purchases in every customer segment.
- Customers aged 60+, Upper-Mid income customers and customers without children have the highest average web purchases within their respective demographic comparisons.
- Maintain the strong store channel while testing cross-channel loyalty offers and segment-specific promotions. Collect matched web session and order data before optimizing actual conversion.

Further details: [Channel insights](reports/channel_insights.md) and [channel performance summary](reports/tables/channel_performance.csv).

## 3. Module Deliverables

```text
data/processed/
└── ifood_segmented.csv
notebooks/
├── 04_Customer_Segmentation.ipynb
└── 05_Channel_Analysis.ipynb
reports/
├── figures/                            # 17 charts
│   ├── segmentation_*.png              # 7 charts
│   └── channel_*.png                   # 10 charts
├── tables/
│   ├── cluster_evaluation.csv
│   ├── customer_segment_profiles.csv
│   ├── channel_by_age.csv
│   ├── channel_by_children.csv
│   ├── channel_by_income.csv
│   ├── channel_by_segment.csv
│   ├── channel_performance.csv
│   └── web_conversion_summary.csv
├── segmentation_insights.md
└── channel_insights.md
requirements-part3.txt
README_Part3.md
```

## 4. Setup and Execution

The analysis was tested on Python 3.13.5. Required libraries include Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn and Jupyter.

From the repository root, create a virtual environment and install dependencies (Windows):

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-part3.txt
.venv\Scripts\python.exe -m ipykernel install --user --name ifood-part3 --display-name "Python (iFood Part 3)"
```

For macOS/Linux, use `.venv/bin/python` instead of `.venv\Scripts\python.exe`.

1. Ensure `data/processed/ifood_cleaned.csv` is available.
2. Open notebook 04, select the installed kernel and run all cells to generate `ifood_segmented.csv`.
3. Open notebook 05 with the same kernel and run all cells to generate channel analysis outputs.
4. Confirm validation checks pass in both notebooks.

## 5. Dashboard Integration

Use [ifood_segmented.csv](data/processed/ifood_segmented.csv) as the customer-level input for segment filtering and channel analysis. It retains the cleaned customer data and adds `Frequency`, `Monetary`, `Cluster` and `Segment`.

- Use `Segment` as the customer segment filter and preserve the fitted labels when filtering.
- Calculate channel KPIs from the filtered customer records rather than averaging precomputed percentages.
- For the web ratio, sum purchases and visits only among customers with positive monthly web visits; return N/A when no eligible visits exist.

## 6. Limitations

- The purchase reporting window is unspecified, whereas web visits cover the last month. The web ratio is an engagement proxy, not a true session conversion rate. Five zero-visit customers are excluded; 786 individual ratios exceed 100%.
- Channel-level revenue, costs and profit are unavailable, so channel ROI and true financial efficiency cannot be calculated.
- Channel users overlap; penetration percentages therefore do not sum to 100%.
- RFM segments describe observed behaviour, not predicted churn or customer lifetime value. Marketing recommendations should be validated through experiments.

---

**Scope:** Customer Segmentation & Channel Analysis only.
