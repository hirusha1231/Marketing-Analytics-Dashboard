<div align="center">

<h1>MARKETING ANALYTICS DASHBOARD</h1>

<p><strong>Customer behaviour, campaign performance and retention opportunities in Power BI</strong></p>
<p>Gamage Recruiters (Pvt) Ltd &nbsp; &bull; &nbsp; DS Internship</p>

<p>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img alt="Pandas data processing" src="https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=flat-square&logo=pandas&logoColor=white" />
  <img alt="Jupyter notebooks" src="https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=flat-square&logo=jupyter&logoColor=white" />
  <img alt="Scikit-learn K-Means" src="https://img.shields.io/badge/Scikit--learn-K--Means-00796B?style=flat-square&logo=scikitlearn&logoColor=white" />
  <img alt="Power BI dashboard" src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat-square" />
  <img alt="Excel KPI validation" src="https://img.shields.io/badge/Excel-KPI%20Validation-217346?style=flat-square" />
</p>

<p>
  <a href="Marketing%20Analytics%20Dashboard%201.pbix"><strong>Power BI Dashboard</strong></a> &nbsp; | &nbsp;
  <a href="reports/Marketing_Analytics_Full_Project_Report.pdf"><strong>Final Report</strong></a> &nbsp; | &nbsp;
  <a href="reports/Marketing_Analytics_Final_Presentation.pdf"><strong>Presentation</strong></a> &nbsp; | &nbsp;
  <a href="reports/Marketing_Analytics_Final_Presentation.pptx"><strong>PowerPoint Slides</strong></a>
</p>

</div>

---

<h2 align="center">About the Project</h2>

Which customers should the marketing team invite back first? The **Marketing Analytics Dashboard** combines purchase history and campaign responses from the **iFood Customer Personality Analysis** dataset to help answer that question.

The team used Python to clean the data, compare purchasing channels and group customers by recency, frequency and spending. Two Power BI pages let managers explore campaign results and customer segments by age, income, education, marital status and household composition.

| Customers | Purchases | Campaigns | Sales channels | Customer segments |
|:---:|:---:|:---:|:---:|:---:|
| **2,018** | **25,347** | **6** | **3** | **4** |

---

<h2 align="center">Project Snapshot</h2>

| Area | Status | Main output |
| --- | :---: | --- |
| Data engineering and preprocessing | Complete | [Cleaned customer dataset](data/processed/ifood_cleaned.csv) |
| Exploratory analysis and KPI modelling | Complete | [Charts](reports/figures/) and [KPI tables](reports/tables/) |
| Customer segmentation and channel analysis | Complete | [Segment profiles](reports/tables/customer_segment_profiles.csv) and [channel comparisons](reports/tables/channel_performance.csv) |
| Dashboard design and development | Complete | [Interactive Power BI dashboard](Marketing%20Analytics%20Dashboard%201.pbix) |
| Testing, insights and presentation | Complete | [Excel KPI checks](reports/KPI_Check_and_Findings.xlsx) and [presentation](reports/Marketing_Analytics_Final_Presentation.pdf) |
| Final report and documentation | Complete | [Project report](reports/Marketing_Analytics_Full_Project_Report.pdf) and reproduction guide |

---

<h2 align="center">Key Findings</h2>

**469 high-value customers accounted for 44.93% of spending, yet averaged 73 days since their last purchase.** Active high-value customers averaged 23 days. The team recommends testing a return offer with the less recent buyers and comparing repeat purchases and profit after costs against a control group.

![Customer share and spending share across the four customer segments](reports/figures/segmentation_value_share.png)

| Marketing question | Finding | Supporting data |
| --- | --- | --- |
| Which campaign had the highest acceptance? | The latest campaign reached 15.41%. Campaign 4 led the earlier offers at 7.68%. | [Campaign rates](reports/tables/campaign_acceptance.csv) |
| Where was spending concentrated? | Wine accounted for 50.47% and meat for 27.35% of spending. | [Category shares](reports/tables/category_share.csv) |
| Where did customers buy? | Of 25,347 purchases, 46.30% were in stores, 32.62% online and 21.08% through catalogs. | [Channel performance](reports/tables/channel_performance.csv) |
| How did response vary by income? | At least one offer was accepted by 49.50% of the highest income group and 15.05% of the lowest. | [KPIs by income](reports/tables/kpi_by_Income_Group.csv) |

---

<h2 align="center">Explore the Dashboard</h2>

Download the [Power BI file](Marketing%20Analytics%20Dashboard%201.pbix) and open it in Power BI Desktop. For a static preview of both pages, see slide 5 of the [presentation](reports/Marketing_Analytics_Final_Presentation.pdf).

1. **Campaign page** — Compare response rates by campaign, age and income. Use the slicers for age, income, children at home, education and marital status.
2. **Customer page** — Compare cluster sizes, income, purchase frequency and average order value. Use the cluster labels below to interpret the numbered groups.
3. **Check a selection** — With all other filters cleared, choose High income. Expect 505 customers and 49.50% acceptance of at least one campaign. Clear the selection to return to 2,018 customers.

To refresh the dashboard, check the local CSV path in Power BI's data source settings and point it to [ifood_segmented.csv](data/processed/ifood_segmented.csv).

---

<h2 align="center">Customer Segments</h2>

| Power BI cluster | Segment | Customers | Mean days since purchase | Spending share |
| --- | --- | ---: | ---: | ---: |
| 0 | Low-Value Active | 559 | 23.6 | 7.04% |
| 1 | High-Value At Risk | 469 | 73.3 | 44.93% |
| 2 | Low-Value Inactive | 564 | 73.3 | 6.69% |
| 3 | High-Value Active | 426 | 22.9 | 41.33% |

K-Means groups customers by standardised **recency, frequency and monetary value (RFM)**. Two clusters scored highest on silhouette (0.436). The team selected four (0.392) to distinguish recent and less recent buyers within each value tier. The at-risk label describes purchase history and does not predict churn.

[Segment profiles](reports/tables/customer_segment_profiles.csv) · [Model evaluation](reports/tables/cluster_evaluation.csv) · [Segment recommendations](reports/segmentation_insights.md) · [Channel insights](reports/channel_insights.md)

---

<h2 align="center">KPI Definitions and Validation</h2>

These benchmarks apply with all filters cleared. Compare the [overall KPI table](reports/tables/kpi_overall.csv) with the [Excel checks and findings](reports/KPI_Check_and_Findings.xlsx).

| KPI | Calculation | Result |
| --- | --- | ---: |
| Customers | Retained customer records | 2,018 |
| Accepted any campaign | 563 unique respondents / 2,018 customers | 27.90% |
| Latest campaign acceptance | 311 positive responses / 2,018 customers | 15.41% |
| Estimated average order value | 1,227,036 in spending / 25,347 purchases | 48.41 |
| Deal dependency | 4,709 recorded deal purchases / 25,347 purchases | 18.58% |
| Complaint rate | 19 customers reporting a complaint / 2,018 customers | 0.94% |

### Interpretation limits

- **Spending** includes all six categories. The source field `MntTotal` excludes gold products. To reproduce dashboard order value, divide six-category spending by total channel purchases. Averaging the preprocessing field `Avg_Order_Value` gives a different result.
- **Deal dependency** includes three records where deal counts exceed channel purchases. Excluding those rows from both sums gives 18.40%.
- **Web engagement** compares historical purchases with monthly visits. The [76.63% proxy](reports/tables/web_conversion_summary.csv) cannot establish a session conversion rate.
- **Campaign results** describe recorded acceptance. Estimating incremental profit requires exposure, cost and control-group data.

---

<h2 align="center">Data and Analysis Workflow</h2>

The [raw iFood file](data/raw/ifood_df.csv) contains 2,205 rows and 39 columns. Preprocessing removed 184 exact duplicates and three rows with negative `MntRegularProds` values. It dropped two constant columns, reconstructed education and marital status, and added customer IDs, purchase totals and demographic groups.

The [cleaned file](data/processed/ifood_cleaned.csv) contains 2,018 rows and 38 columns. Segmentation adds four fields for a total of 42. See the [data dictionary](data/raw/dictionary.png) for original variable definitions.

| Run order | Notebook | Main output |
| --- | --- | --- |
| 01 | [Data preprocessing](notebooks/01_Data_Preprocessing.ipynb) | Cleaned customer records |
| 02 | [Exploratory data analysis](notebooks/02_Exploratory_Data_Analysis.ipynb) | Demographic comparisons and spending distributions |
| 03 | [KPI analysis](notebooks/03_KPI_Analysis.ipynb) | Campaign, category and customer group metrics |
| 04 | [Customer segmentation](notebooks/04_Customer_Segmentation.ipynb) | RFM profiles, model evaluation and segmented CSV |
| 05 | [Channel analysis](notebooks/05_Channel_Analysis.ipynb) | Channel reach, purchase mix and web engagement |

Browse the [charts](reports/figures/) and [summary tables](reports/tables/) without running Python.

---

<h2 align="center">Getting Started</h2>

Use Python 3.10 or later. From a terminal, clone the repository and create a virtual environment.

```bash
git clone https://github.com/hirusha1231/Marketing-Analytics-Dashboard.git
cd Marketing-Analytics-Dashboard
python -m venv .venv
```

Activate it with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS and Linux. Then run the following from the repository root.

```bash
python -m pip install pandas numpy matplotlib seaborn scikit-learn threadpoolctl jupyter
python -m notebook
```

Run notebooks 01 through 05 in order. Alternatively, run `python notebooks/01_data_preprocessing.py` instead of notebook 01, then continue with 02. Notebook 05 uses the segmented file from 04. Rerunning the workflow can overwrite generated CSVs and charts.

---

<h2 align="center">Team Members</h2>

<p align="center"><strong>DS Internship &nbsp; &bull; &nbsp; Gamage Recruiters (Pvt) Ltd</strong></p>

| # | Team member | # | Team member |
| :---: | --- | :---: | --- |
| 01 | Hirusha Premarathne | 06 | Tharaka Samaraweera |
| 02 | Himaya Rathnayaka | 07 | Yohan Shanuka |
| 03 | Senara Thennakoon | 08 | Manesha Dahanayake |
| 04 | Hashini Rathnayake | 09 | Uththara Jayasundara |
| 05 | Kavishka Dilshan | 10 | Ahamed Mafath |

---

<h2 align="center">Dataset Attribution</h2>

This educational project uses the **iFood Customer Personality Analysis** dataset. Dataset use and redistribution remain subject to the original provider's terms.
