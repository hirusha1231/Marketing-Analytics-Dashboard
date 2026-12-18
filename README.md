# 📊 Marketing Analytics Dashboard

### Turning Customer Data into Actionable Marketing Insights

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10+-blue?logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Analytics-Marketing-orange](https://img.shields.io/badge/Analytics-Marketing-orange)" />
&#x20; \<img src="[https://img.shields.io/badge/Dashboard-Interactive-FF4B4B?logo=streamlit&logoColor=white](https://img.shields.io/badge/Dashboard-Interactive-FF4B4B?logo=streamlit\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Machine%20Learning-Customer%20Segmentation-purple](https://img.shields.io/badge/Machine%20Learning-Customer%20Segmentation-purple)" />
&#x20; \<img src="[https://img.shields.io/badge/Project-Completed-success](https://img.shields.io/badge/Project-Completed-success)" />
\</p>

---

## 📌 Overview

The **Marketing Analytics Dashboard** is an interactive data analytics project developed to transform customer data into meaningful business insights.

Using the **iFood Customer Personality Analysis Dataset**, this project explores customer demographics, purchasing behaviour, product preferences, marketing campaign effectiveness, and purchasing-channel performance.

Through data engineering, exploratory data analysis, KPI modelling, customer segmentation, and interactive visualization, the project provides a comprehensive view of customer behaviour and marketing performance.

The dashboard enables businesses to understand their customers better, evaluate marketing strategies, identify valuable customer segments, and make data-driven marketing decisions.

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

**File:** `ifood_df.csv`

The dataset contains customer-level information covering demographics, household characteristics, purchasing behaviour, product spending, marketing campaign responses, and customer engagement.

| Dataset Information | Details                          |
| ------------------- | -------------------------------- |
| Total Records       | 2,205 customers                  |
| Total Features      | 39                               |
| Data Type           | Structured tabular data          |
| Analysis Level      | Customer-level                   |
| Primary Focus       | Marketing and Customer Analytics |

### Feature Categories

| Category             | Features                                                     |
| -------------------- | ------------------------------------------------------------ |
| Demographics         | Age, Income, Marital Status, Education Level                 |
| Household            | Kidhome, Teenhome                                            |
| Product Spending     | Wines, Fruits, Meat, Fish, Sweets, Gold                      |
| Purchasing Behaviour | Deals, Web, Catalog, Store Purchases                         |
| Customer Engagement  | Web Visits, Recency                                          |
| Campaign Performance | AcceptedCmp1–AcceptedCmp5, Response                          |
| Customer Feedback    | Complain                                                     |
| Engineered Features  | Customer_Days, MntTotal, MntRegularProds, AcceptedCmpOverall |

The dataset also includes encoded demographic variables for marital status and education level.

## ⚙️ Project Workflow

The project follows a structured analytics pipeline, from raw data preparation to business insight generation.

1. **Data Engineering & Preprocessing**

   - Handled missing values and duplicate records.
   - Identified and addressed invalid and negative values.
   - Removed zero-variance features.
   - Reconstructed demographic categories.
   - Created additional customer-level KPI features.
   - Prepared the cleaned dataset for analysis.

2. **Exploratory Data Analysis & KPI Modelling**

   - Explored demographic and customer spending distributions.
   - Analyzed product category revenue contributions.
   - Evaluated marketing campaign acceptance.
   - Calculated key marketing and customer behaviour KPIs.
   - Identified trends and relationships within the dataset.

3. **Customer Segmentation & Channel Analysis**

   - Compared Web, Catalog, and In-Store purchasing performance.
   - Analyzed website visit-to-purchase conversion.
   - Applied customer segmentation using RFM analysis and/or K-Means clustering.
   - Developed customer segment profiles based on purchasing behaviour.

4. **Interactive Dashboard Development**

   - Designed an interactive dashboard.
   - Implemented demographic filters and KPI cards.
   - Visualized campaign, product, channel, and customer segment performance.
   - Integrated analytical findings into an accessible interface.

5. **Dashboard Testing & Business Insights**

   - Validated KPI calculations and dashboard filters.
   - Tested visualization accuracy and consistency.
   - Extracted actionable business insights.
   - Prepared the final presentation of findings.

## 📈 Key Performance Indicators (KPIs)

The project focuses on the following marketing and customer analytics metrics.

| KPI                            | Description                                                                                                                    |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| Campaign Acceptance Rate       | Percentage of customers who accepted a marketing campaign.                                                                     |
| Product Category Revenue Share | Contribution of each product category to total customer spending.                                                              |
| Average Order Value (AOV)      | Average purchase value across customer transactions, using the available customer-level purchase data as the analytical basis. |
| Deal Dependency                | Measures customer reliance on discounted purchases.                                                                            |
| Complaint Rate                 | Percentage of customers who submitted complaints.                                                                              |
| Web Conversion Rate            | Measures the conversion of website visits into web purchases using the available monthly engagement and purchasing measures.   |
| Channel Performance            | Compares customer purchasing activity across Web, Catalog, and In-Store channels.                                              |

## 👥 Customer Segmentation

Customer segmentation is used to identify groups of customers with similar purchasing characteristics and engagement patterns.

The analysis applies RFM-based analysis and/or K-Means clustering to understand customer behaviour.

The segmentation considers:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** Customer purchasing activity.
- **Monetary Value:** Customer spending behaviour.

The resulting customer profiles help identify valuable customers, understand purchasing patterns, and support targeted marketing strategies.

## 🛒 Marketing Channel Analysis

The project evaluates three major purchasing channels:

| Channel     | Description                                         |
| ----------- | --------------------------------------------------- |
| 🌐 Web      | Purchases made through the company's website.       |
| 📖 Catalog  | Purchases made using the company's product catalog. |
| 🏬 In-Store | Purchases made directly at physical stores.         |

Channel analysis focuses on purchase activity, customer engagement, and the relationship between website visits and web purchases.

## 🖥️ Interactive Dashboard

The dashboard brings together the project's analytical results through interactive visualizations and customer-level filtering.

**Dashboard components include:**

- Customer demographic overview.
- Overall marketing performance KPI cards.
- Campaign acceptance analysis.
- Product category spending and revenue distribution.
- Purchasing channel comparison.
- Customer segmentation and segment profiles.
- Interactive demographic filters.

## 🛠️ Technologies & Tools

| Technology           | Purpose                                    |
| -------------------- | ------------------------------------------ |
| Python               | Data processing and analysis               |
| Pandas & NumPy       | Data cleaning and manipulation             |
| Matplotlib & Seaborn | Exploratory data visualization             |
| Scikit-learn         | Customer segmentation and machine learning |
| Streamlit / Power BI | Interactive dashboard development          |
| Jupyter Notebook     | Analysis and experimentation               |
| Git & GitHub         | Version control and collaboration          |

## 📁 Repository Structure

```text
Marketing-Analytics-Dashboard/
│
├── data/
│   ├── raw/
│   │   └── ifood_df.csv
│   │
│   └── processed/
│       └── ifood_cleaned.csv
│
├── notebooks/
│   ├── 01_Data_Preprocessing.ipynb
│   ├── 02_Exploratory_Data_Analysis.ipynb
│   ├── 03_KPI_Analysis.ipynb
│   ├── 04_Customer_Segmentation.ipynb
│   └── 05_Channel_Analysis.ipynb
│
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── figures/
│   └── final_report.pdf
│
├── presentation/
│   └── final_presentation.pptx
│
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure represents the logical organization of the project; individual filenames may vary depending on the final implementation.*

## 🚀 Getting Started

Follow these steps to run the project locally.

**1. Clone the repository**

```bash
git clone https://github.com/your-username/Marketing-Analytics-Dashboard.git
```

**2. Navigate to the project directory**

```bash
cd Marketing-Analytics-Dashboard
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Launch the dashboard (Streamlit implementation)**

```bash
streamlit run dashboard/app.py
```

Open the local URL displayed in your terminal to explore the dashboard.

## 💡 Business Value

The project demonstrates how customer analytics can support smarter marketing decisions by:

- Identifying high-value customer groups.
- Understanding customer purchasing preferences.
- Evaluating marketing campaign effectiveness.
- Identifying the most effective purchasing channels.
- Understanding customer engagement and discount dependency.
- Supporting more targeted marketing strategies.
- Improving customer relationship and retention strategies.

## 👨‍💻 Contributors

This project was collaboratively developed by a team of four undergraduate students as a practical application of data science, customer analytics, and business intelligence.

Each team member contributed to different stages of the analytics pipeline, including data engineering, exploratory analysis, KPI modelling, customer segmentation, dashboard development, testing, and documentation.

## 📜 License & Dataset Attribution

This project is developed for educational and analytical purposes using the iFood Customer Personality Analysis dataset.

Dataset attribution and usage are subject to the original dataset provider's terms and conditions.

---

\<p align="center">   \<b>Marketing Analytics Dashboard\</b>\<br/>   Turning Data into Decisions. Driving Smarter Marketing. \</p>
