# 📊 Marketing Analytics Dashboard

<p align="center">
  <strong>Turning Customer Data into Actionable Marketing Insights</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Analytics-Marketing-orange" alt="Marketing Analytics">
  <img src="https://img.shields.io/badge/Dashboard-Interactive-FF4B4B?logo=streamlit&logoColor=white" alt="Interactive Dashboard">
  <img src="https://img.shields.io/badge/Machine%20Learning-Customer%20Segmentation-purple" alt="Customer Segmentation">
  <img src="https://img.shields.io/badge/Status-In%20Progress-yellow" alt="Project Status">
</p>

---

## 📌 Overview

The **Marketing Analytics Dashboard** is an interactive data analytics project developed to transform customer data into meaningful business insights.

Using the **iFood Customer Personality Analysis Dataset**, this project explores customer demographics, purchasing behaviour, product preferences, marketing campaign effectiveness, and purchasing-channel performance.

Through data engineering, exploratory data analysis, KPI modelling, customer segmentation, and interactive visualization, the project aims to provide a comprehensive view of customer behaviour and marketing performance.

**The main objective is to understand customer behaviour, evaluate marketing strategies, and support data-driven business decisions.**

## 🎯 Project Objectives

- Analyze customer demographics and purchasing behaviour.
- Evaluate the effectiveness of marketing campaigns.
- Identify customer spending patterns and product preferences.
- Measure the performance of Web, Catalog, and In-Store purchasing channels.
- Analyze customer engagement and website visit-to-purchase conversion.
- Segment customers based on purchasing behaviour and monetary value.
- Develop an interactive dashboard to communicate actionable business insights.

## 📂 Dataset

**Dataset:** iFood Customer Personality Analysis

| Version | File | Records | Features | Notes |
|---|---|---|---|---|
| Raw | `data/raw/ifood_df.csv` | 2,205 | 39 | Original structured customer-level dataset (+ `data/raw/dictionary.png`) |
| Cleaned | `data/processed/ifood_cleaned.csv` | 2,018 | 38 | Deduplicated, anomaly-free dataset with engineered KPI & filter columns |

### Feature Categories

| Category | Features |
|---|---|
| Demographics | `Age`, `Income`, `Marital_Status`, `Education_Level` |
| Household | `Kidhome`, `Teenhome`, `Total_Children` |
| Product Spending | `MntWines`, `MntFruits`, `MntMeatProducts`, `MntFishProducts`, `MntSweetProducts`, `MntGoldProds` |
| Purchasing Behaviour | `NumDealsPurchases`, `NumWebPurchases`, `NumCatalogPurchases`, `NumStorePurchases`, `Total_Purchases` |
| Customer Engagement | `NumWebVisitsMonth`, `Recency`, `Web_Conversion` |
| Campaign Performance | `AcceptedCmp1`–`AcceptedCmp5`, `Response`, `AcceptedCmpOverall`, `Total_Campaigns_Accepted` |
| Customer Feedback | `Complain` |
| Engineered & Filter Features | `Customer_ID`, `Customer_Days`, `MntTotal`, `MntRegularProds`, `Avg_Order_Value`, `Deal_Dependency`, `Age_Group`, `Income_Group` |

> **Team Convention:** In EDA and KPI analysis (`02_Exploratory_Data_Analysis.ipynb` and `03_KPI_Analysis.ipynb`), total customer spend is calculated across all six product categories **including `MntGoldProds`** (since the dataset's precomputed `MntTotal` excludes gold products).

## ⚙️ Project Progress & Workflow

| Stage | Status | Deliverable(s) |
|---|---|---|
| 1. Data Engineering & Preprocessing | ✅ Completed | `notebooks/01_Data_Preprocessing.ipynb`, `notebooks/01_data_preprocessing.py`, `data/processed/ifood_cleaned.csv` |
| 2. Exploratory Data Analysis (EDA) | ✅ Completed | `notebooks/02_Exploratory_Data_Analysis.ipynb`, `reports/figures/eda_*.png`, `reports/tables/spend_by_*.csv` |
| 3. KPI Modelling & Findings | ✅ Completed | `notebooks/03_KPI_Analysis.ipynb`, `reports/figures/kpi_*.png`, `reports/tables/kpi_*.csv`, `reports/KPI_Check_and_Findings.xlsx` |
| 4. Customer Segmentation & Channel Analysis | 🚧 Planned | `notebooks/04_Customer_Segmentation.ipynb`, `notebooks/05_Channel_Analysis.ipynb` |
| 5. Interactive Dashboard & Final Report | 🚧 Planned | `dashboard/app.py`, `reports/final_report.pdf`, `presentation/final_presentation.pptx` |

### Completed Pipeline Details

1. **Data Engineering & Preprocessing (`01_Data_Preprocessing.ipynb` / `01_data_preprocessing.py`)**
   - Removed **184 duplicate rows** (2,205 → 2,021).
   - Removed **3 rows** containing negative anomalies in `MntRegularProds` (2,021 → 2,018).
   - Dropped zero-variance columns (`Z_CostContact`, `Z_Revenue`).
   - Reconstructed readable `Marital_Status` and `Education_Level` columns from one-hot encoded flags.
   - Engineered `Customer_ID`, `Total_Purchases`, `Total_Campaigns_Accepted`, `Avg_Order_Value`, `Deal_Dependency`, `Web_Conversion`, `Total_Children`, `Age_Group`, and `Income_Group`.

2. **Exploratory Data Analysis (`02_Exploratory_Data_Analysis.ipynb`)**
   - Analyzed demographic distributions, spending skewness, and income/household effects.
   - Generated 5 EDA charts in `reports/figures/` and 5 demographic spend summary tables in `reports/tables/`.

3. **KPI Modelling (`03_KPI_Analysis.ipynb`)**
   - Evaluated overall and group-level marketing KPIs across Age, Income, Education, Marital Status, and Total Children.
   - Exported 4 KPI charts in `reports/figures/`, 8 KPI tables in `reports/tables/`, and `reports/KPI_Check_and_Findings.xlsx`.

## 📈 Key Performance Indicators & Findings

### Overall KPI Summary (`n = 2,018` customers)

| KPI | Value | Definition |
|---|---|---|
| Accepted Any Campaign | **27.90%** | Customers who accepted at least one campaign (`Cmp1`–`Cmp5` or `Response`) |
| Last Campaign Acceptance (`Response`) | **15.41%** | Customers who accepted the most recent campaign |
| Estimated Average Order Value (AOV) | **48.41** | Total spend (including Gold) / total direct purchases (`Web + Catalog + Store`) |
| Deal Dependency | **18.58%** | Discounted purchases / total direct purchases |
| Complaint Rate | **0.94%** | Percentage of customers who submitted a complaint (19 customers) |

### Highlight Insights from EDA & KPI Analysis

- **Spending Concentration:** Mean spend is **608** vs. median **397.5**; the top 20% of customers account for **52.2%** of total spending.
- **Income Drives Spend & Response:** Income correlates strongly with total spend (`r = 0.82`). High-income customers average **1,369.4** spend, **49.5%** overall campaign acceptance, **70.28** AOV, and only **7.18%** deal dependency (vs. **38.93%** for Low-income customers).
- **Children Impact Spending & Web Behaviour:** Customers with no children average **1,121.8** spend and **45.94%** campaign acceptance, whereas households with 1–2 children spend substantially less (**473.4** and **248.7**), rely more on deals, and visit the website more frequently.
- **Product Revenue Mix:** Wine (**50.47%**) and Meat (**27.35%**) generate **77.82%** of total revenue, followed by Gold (**7.16%**), Fish (**6.19%**), Sweets (**4.49%**), and Fruits (**4.34%**).
- **Campaign Performance:** Acceptance across `Cmp1`–`Cmp5` ranged from **6.59%–7.68%**, except `Cmp2` (**1.29%**), before rising to **15.41%** in the latest campaign (`Response`).

## 👥 Customer Segmentation *(Planned)*

Customer segmentation will identify groups of customers with similar purchasing characteristics and engagement patterns using RFM-based analysis and/or K-Means clustering across:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** Customer purchasing activity.
- **Monetary Value:** Customer spending behaviour.

## 🛒 Marketing Channel Analysis *(Planned)*

Channel analysis will compare **Web**, **Catalog**, and **In-Store** purchasing performance alongside website visit-to-purchase conversion.

## 🖥️ Interactive Dashboard *(Planned)*

The upcoming dashboard (`dashboard/app.py`) will bring together demographic filters, KPI cards, campaign acceptance views, product category breakdowns, channel comparisons, and customer segment profiles.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data cleaning and manipulation |
| Matplotlib & Seaborn | Exploratory data visualization |
| Scikit-learn | Customer segmentation and machine learning *(planned)* |
| Streamlit / Power BI | Interactive dashboard development *(planned)* |
| Jupyter Notebook | Analysis and experimentation |
| Git & GitHub | Version control and collaboration |

## 🔄 Overall System Architecture

```mermaid
flowchart TD
    A["📂 Raw Customer Dataset"] --> B["Data Engineering & Preprocessing"]
    B --> C["Cleaned Customer Dataset"]
    C --> D["Exploratory Data Analysis"]
    C --> E["KPI Modelling"]
    C --> F["Customer Segmentation (Planned)"]
    C --> G["Marketing Channel Analysis (Planned)"]
    D --> H["Business Insights & Reports"]
    E --> H
    F --> H
    G --> H
    H --> I["📊 Interactive Dashboard (Planned)"]
    I --> J["Marketing Decisions"]
```

## 📁 Repository Structure

```text
Marketing-Analytics-Dashboard/
│
├── data/
│   ├── raw/
│   │   ├── dictionary.png
│   │   └── ifood_df.csv
│   └── processed/
│       └── ifood_cleaned.csv
│
├── notebooks/
│   ├── 01_Data_Preprocessing.ipynb
│   ├── 01_data_preprocessing.py
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   └── 03_KPI_Analysis.ipynb
│
├── reports/
│   ├── figures/
│   │   ├── eda_correlations.png
│   │   ├── eda_demographics.png
│   │   ├── eda_income_vs_spend.png
│   │   ├── eda_spend_by_group.png
│   │   ├── eda_spend_distribution.png
│   │   ├── kpi_acceptance_by_group.png
│   │   ├── kpi_aov_deals_by_income.png
│   │   ├── kpi_campaign_acceptance.png
│   │   └── kpi_category_share.png
│   ├── tables/
│   │   ├── campaign_acceptance.csv
│   │   ├── category_share.csv
│   │   ├── kpi_by_Age_Group.csv
│   │   ├── kpi_by_Education_Level.csv
│   │   ├── kpi_by_Income_Group.csv
│   │   ├── kpi_by_Marital_Status.csv
│   │   ├── kpi_by_Total_Children.csv
│   │   ├── kpi_overall.csv
│   │   ├── spend_by_Age_Group.csv
│   │   ├── spend_by_Education_Level.csv
│   │   ├── spend_by_Income_Group.csv
│   │   ├── spend_by_Marital_Status.csv
│   │   └── spend_by_Total_Children.csv
│   └── KPI_Check_and_Findings.xlsx
│
├── .gitignore
└── README.md
```

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/hirusha1231/Marketing-Analytics-Dashboard.git
cd Marketing-Analytics-Dashboard
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
```

Windows (PowerShell / CMD):

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**3. Install core dependencies**

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

**4. Run preprocessing and analysis notebooks**

To regenerate `data/processed/ifood_cleaned.csv`:

```bash
python notebooks/01_data_preprocessing.py
```

To explore and re-run the analysis notebooks:

```bash
jupyter notebook
```

Open `notebooks/01_Data_Preprocessing.ipynb`, `notebooks/02_Exploratory_Data_Analysis.ipynb`, and `notebooks/03_KPI_Analysis.ipynb`.

## 💡 Business Value

This project demonstrates how customer analytics can support smarter marketing decisions by:

- Identifying high-value customer groups.
- Understanding customer purchasing preferences.
- Evaluating marketing campaign effectiveness.
- Identifying effective purchasing channels.
- Understanding customer engagement and discount dependency.
- Supporting targeted marketing strategies.
- Improving customer relationship and retention strategies.

## 👨‍💻 Contributors

This project is collaboratively developed by a team of four undergraduate students as a practical application of data science, customer analytics, and business intelligence.

Each team member contributes to different stages of the analytics pipeline, including data engineering, exploratory analysis, KPI modelling, customer segmentation, dashboard development, testing, and documentation.

## 📜 License & Dataset Attribution

This project is developed for educational and analytical purposes using the iFood Customer Personality Analysis dataset.

Dataset attribution and usage are subject to the original dataset provider's terms and conditions.

---

<p align="center">
  <strong>Marketing Analytics Dashboard</strong><br>
  Turning Data into Decisions. Driving Smarter Marketing.
</p>
