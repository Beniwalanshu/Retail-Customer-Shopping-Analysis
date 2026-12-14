import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/retail_customer_shopping_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

print("=== DATASET OVERVIEW ===")
print(f"Total Rows: {len(df)}, Unique Customers: {df['Customer_ID'].nunique()}")
print(f"Total Net Revenue: ₹{df['Net_Amount_INR'].sum():,.2f}")

# 1. Category-wise Performance
cat_summary = df.groupby("Category").agg(
    Orders=("Transaction_ID", "count"),
    Total_Revenue=("Net_Amount_INR", "sum"),
    Avg_Order_Value=("Net_Amount_INR", "mean"),
    Avg_Rating=("Review_Rating", "mean")
).sort_values(by="Total_Revenue", ascending=False)
print("\n=== CATEGORY PERFORMANCE ===")
print(cat_summary)

# 2. City-wise Revenue
city_summary = df.groupby("City")["Net_Amount_INR"].agg(["count", "sum", "mean"]).sort_values(by="sum", ascending=False)
print("\n=== TOP CITIES BY REVENUE ===")
print(city_summary)

# 3. RFM (Recency, Frequency, Monetary) Customer Segmentation
snapshot_date = df["Date"].max() + pd.Timedelta(days=1)
rfm = df.groupby("Customer_ID").agg(
    Recency=("Date", lambda x: (snapshot_date - x.max()).days),
    Frequency=("Transaction_ID", "count"),
    Monetary=("Net_Amount_INR", "sum")
).reset_index()

rfm["R_Score"] = pd.qcut(rfm["Recency"], 4, labels=[4, 3, 2, 1])
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4])
rfm["M_Score"] = pd.qcut(rfm["Monetary"], 4, labels=[1, 2, 3, 4])
rfm["RFM_Score"] = rfm[["R_Score", "F_Score", "M_Score"]].astype(int).sum(axis=1)

def segment_customer(score):
    if score >= 10:
        return "Champions"
    elif score >= 8:
        return "Loyal Customers"
    elif score >= 6:
        return "Potential Loyalists"
    else:
        return "At Risk / Hibernating"

rfm["Segment"] = rfm["RFM_Score"].apply(segment_customer)
print("\n=== RFM CUSTOMER SEGMENTS ===")
print(rfm["Segment"].value_counts())

rfm.to_csv("data/customer_rfm_segments.csv", index=False)
print("\nSaved RFM segments to data/customer_rfm_segments.csv")
