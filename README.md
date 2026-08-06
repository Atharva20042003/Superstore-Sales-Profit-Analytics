# 📊 Superstore Sales & Profit Analytics Dashboard

An end-to-end Data Analytics project utilizing **Python**, **SQL**, and **Power BI** to analyze 9,994+ retail sales records, derive actionable business insights, and visualize key performance indicators (KPIs).

---

## 📌 Project Overview
This project provides a comprehensive analysis of sales performance, profitability, customer segments, shipping modes, and regional trends for a US-based retail store. The primary goal is to empower executive stakeholders with data-driven insights to optimize profit margins, identify underperforming categories, and mitigate business losses.

---

## 🎯 Project Objectives
- **Data Cleaning & Transformation:** Handle missing values, ensure data type consistency, and structure clean data models.
- **Exploratory Data Analysis (EDA):** Perform in-depth quantitative analysis using Python (`pandas`, `matplotlib`, `seaborn`) and SQL queries.
- **DAX & Metrics Modeling:** Formulate custom DAX measures in Power BI for core KPIs (Total Sales, Total Profit, Profit Margin %, Total Orders, Total Customers).
- **Executive Dashboarding:** Design an interactive dashboard with dynamic slicers, temporal sales trends, state-level performance charts, and loss-making product breakdowns.

---

## 🛠️ Tech Stack
- **Data Cleaning & Analysis:** Python (`Pandas`, `NumPy`, `Matplotlib`, `Seaborn`)
- **Querying & Relational Analysis:** SQL (PostgreSQL / MySQL)
- **Data Visualization & Dashboarding:** Power BI Desktop (DAX, Power Query)
- **Documentation & Version Control:** Git & GitHub

---

## 📂 Project Folder Structure
├── data/                       # Raw dataset source (Superstore.csv)
├── python/                     # Python scripts & Jupyter Notebooks for EDA
│   └── eda_analysis.ipynb
├── sql/                        # SQL scripts for data extraction and insights
│   └── SQL_Queries.sql
├── dashboard/                  # Power BI report files (.pbix)
│   └── Superstore_Sales_Analytics.pbix
├── screenshots/                # HD Dashboard screenshots & visual preview
│   └── powerbi_dashboard.png
└── README.md                   # Detailed project documentation


---

## 🔄 End-to-End Workflow

1. **Phase 1: Data Ingestion & Preprocessing (Python)**
   - Loaded raw dataset (`Superstore.csv`) into Pandas DataFrame.
   - Checked for duplicate entries, missing values, and mismatched data types.
   - Derived new temporal and analytical columns (`YearMonth`, `Profit Margin`).

2. **Phase 2: Database Querying (SQL)**
   - Created relational tables and imported clean sales data.
   - Formulated SQL queries utilizing aggregations (`SUM`, `AVG`), `GROUP BY`, `ORDER BY`, and `HAVING` clauses.
   - Isolated top-performing regions, underperforming products, and shipping preference patterns.

3. **Phase 3: Interactive Visualizations (Power BI)**
   - Built custom DAX measures for dynamic evaluation:
     - `Total Sales` = `SUM(Orders[Sales])`
     - `Total Profit` = `SUM(Orders[Profit])`
     - `Profit Margin %` = `DIVIDE([Total Profit], [Total Sales], 0)`
   - Integrated dynamic slicers (Category, Region, Segment, Order Year) for cross-filtering across all visual cards.

---

## 📈 Key Business Insights
- **Top Revenue Category:** **Technology** generates the highest sales volume and profit margins, closely followed by Office Supplies.
- **Loss Mitigation:** Multiple product lines (e.g., specific Printers and Furniture sub-categories) reflect significant negative profit margins despite high sales volume, signaling the need for revised pricing strategies and shipping fee adjustments.
- **Geographic Performance:** California and New York lead overall sales generation across the US market.
- **Fulfillment Preference:** **Standard Class** remains the predominant shipping choice chosen by retail customers.

---

## 📸 Dashboard Preview
![Superstore Sales Dashboard](screenshots/powerbi_dashboard.png)

---

## 🔮 Future Enhancements
- Automate the data ingestion pipeline using Python ETL scripts and Apache Airflow.
- Deploy an ML model for predictive sales forecasting and dynamic discount optimization.
- Connect Power BI live to cloud data repositories (AWS RDS / PostgreSQL / Snowflake).

---

## ✍️ Author & Contact
- **Name:** Your Name
- **GitHub:** [github.com/your-username](https://github.com/)
- **LinkedIn:** [linkedin.com/in/your-profile](https://linkedin.com/)