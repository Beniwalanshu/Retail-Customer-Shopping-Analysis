# Retail Customer Shopping Behavior Analysis

Complete end-to-end data analytics project portfolio pack covering customer demographics, purchasing patterns, seasonal trends, payment preferences, and RFM segmentation.

## Project Structure

```text
Retail-Customer-Shopping-Analysis/
├── data/
│   └── retail_customer_shopping_data.csv   # 2,000 synthetic Indian retail transactions
├── notebooks/
│   └── customer_shopping_eda.py            # Python script for EDA & RFM segmentation
├── sql/
│   └── shopping_analysis_queries.sql       # Business intelligence SQL queries
├── reports/
│   └── Retail_Shopping_Analysis_Report.xlsx # Interactive Excel dashboard with charts
└── README.md                               # Project documentation
```

## Key Metrics & Dimensions
- **Timeframe:** Jan 2025 – Dec 2025 (2,000 transactions across 450 unique customers)
- **Categories:** Apparel & Fashion, Electronics & Gadgets, Groceries & Staples, Home & Kitchen, Beauty & Personal Care, Footwear
- **Regions:** Top 10 Indian Tier-1 & Tier-2 cities (Mumbai, Delhi NCR, Bengaluru, Hyderabad, Pune, etc.)
- **Payment Modes:** UPI, Credit Card, Debit Card, COD, Net Banking, Wallet

## How to Use
1. Open `reports/Retail_Shopping_Analysis_Report.xlsx` to view dynamic KPI cards, category summaries, and embedded charts.
2. Run `python notebooks/customer_shopping_eda.py` to generate RFM customer segments (`Champions`, `Loyal Customers`, `Potential Loyalists`, `At Risk`).
3. Import `data/retail_customer_shopping_data.csv` into any SQL database (PostgreSQL, MySQL, SQLite) and run `sql/shopping_analysis_queries.sql`.
