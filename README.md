# Retail Customer Shopping Behavior Analysis

End-to-end Data Analytics project analyzing **2,000 Indian retail transactions** across **443 unique customers** (₹1.90 Crore net revenue) using **Python (Pandas)**, **SQL**, and **Microsoft Excel** to uncover category performance, regional demand, payment adoption, and **RFM customer segments**.

---

## Executive Summary & Key Metrics

| Metric | Value | Key Takeaway |
| :--- | :--- | :--- |
| **Total Net Revenue** | **₹1,90,29,432 (₹1.90 Cr)** | Driven primarily by Electronics & Apparel |
| **Total Transactions** | **2,000 Orders** | Across 6 product categories and 10 Indian cities |
| **Unique Customers** | **443 Customers** | 49.7% classified as Champions or Loyal Customers |
| **Top Revenue Category** | **Electronics & Gadgets (₹87.18L)** | 45.8% of total revenue with ₹30,591 Avg Order Value |
| **Highest Order Volume** | **Apparel & Fashion (530 Orders)** | Closely followed by Groceries & Staples (496 Orders) |
| **Top City Market** | **Mumbai (₹41.38L)** | Followed by Delhi NCR (₹37.17L) and Bengaluru (₹26.86L) |
| **Dominant Payment Mode** | **UPI (~45% Share)** | Strong digital-first payment preference across Tier-1/2 cities |

---

## Visual Insights & Analysis

### 1. Product Category Revenue & Order Volume
![Category Revenue Performance](images/category_revenue_performance.png)

### 2. Monthly Revenue Trend (FY 2025)
![Monthly Revenue Trend](images/monthly_revenue_trend.png)

### 3. Regional Demand & Payment Method Adoption
![City and Payment Insights](images/city_and_payment_insights.png)

### 4. RFM (Recency, Frequency, Monetary) Customer Segmentation
![RFM Customer Segments](images/rfm_customer_segments.png)

---

## Project Structure

```text
Retail-Customer-Shopping-Analysis/
├── data/
│   ├── retail_customer_shopping_data.csv   # 2,000 retail transactions dataset
│   └── customer_rfm_segments.csv           # Generated RFM scores & customer segments
├── images/
│   ├── category_revenue_performance.png    # Category revenue & order volume chart
│   ├── monthly_revenue_trend.png           # Monthly sales trend visualization
│   ├── city_and_payment_insights.png       # Top cities & UPI/card share charts
│   └── rfm_customer_segments.png           # RFM customer segmentation breakdown
├── notebooks/
│   └── customer_shopping_eda.py            # Python script for EDA & RFM modeling
├── sql/
│   └── shopping_analysis_queries.sql       # Business intelligence SQL queries
├── reports/
│   └── Retail_Shopping_Analysis_Report.xlsx # Interactive Excel dashboard with KPIs & charts
└── README.md                               # Project documentation & visual report
```

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Beniwalanshu/Retail-Customer-Shopping-Analysis.git
   cd Retail-Customer-Shopping-Analysis
   ```
2. **Run Python EDA & RFM Segmentation:**
   ```bash
   python notebooks/customer_shopping_eda.py
   ```
3. **Explore Excel Dashboard:**
   Open `reports/Retail_Shopping_Analysis_Report.xlsx` to view dynamic KPI formulas (`SUMIF`, `COUNTIF`, `AVERAGEIF`) and interactive charts.
4. **Run SQL Queries:**
   Import `data/retail_customer_shopping_data.csv` into SQLite/MySQL as `retail_shopping` and execute `sql/shopping_analysis_queries.sql`.
