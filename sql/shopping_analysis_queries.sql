-- Retail Customer Shopping Analysis SQL Queries

-- 1. Total Revenue, Orders, and Average Order Value by Category
SELECT 
    Category,
    COUNT(Transaction_ID) AS Total_Orders,
    SUM(Quantity) AS Total_Units_Sold,
    ROUND(SUM(Net_Amount_INR), 2) AS Total_Revenue_INR,
    ROUND(AVG(Net_Amount_INR), 2) AS Avg_Order_Value_INR,
    ROUND(AVG(Review_Rating), 2) AS Avg_Rating
FROM retail_shopping
GROUP BY Category
ORDER BY Total_Revenue_INR DESC;

-- 2. Monthly Revenue Trend & Festive Spike Analysis
SELECT 
    STRFTIME('%Y-%m', Date) AS Year_Month,
    Season,
    COUNT(Transaction_ID) AS Order_Count,
    ROUND(SUM(Net_Amount_INR), 2) AS Monthly_Revenue_INR
FROM retail_shopping
GROUP BY Year_Month, Season
ORDER BY Year_Month;

-- 3. Payment Method Adoption Across Cities
SELECT 
    City,
    Payment_Method,
    COUNT(*) AS Txn_Count,
    ROUND(SUM(Net_Amount_INR), 2) AS Revenue_INR
FROM retail_shopping
GROUP BY City, Payment_Method
ORDER BY City, Txn_Count DESC;

-- 4. Subscription vs Non-Subscription Customer Spend Comparison
SELECT 
    Subscription_Status,
    COUNT(DISTINCT Customer_ID) AS Unique_Customers,
    COUNT(Transaction_ID) AS Total_Orders,
    ROUND(AVG(Net_Amount_INR), 2) AS Avg_Spend_Per_Order,
    ROUND(SUM(Net_Amount_INR) / COUNT(DISTINCT Customer_ID), 2) AS Customer_Lifetime_Value
FROM retail_shopping
GROUP BY Subscription_Status;

-- 5. Top 10 High-Value Customers
SELECT 
    Customer_ID,
    City,
    Gender,
    COUNT(Transaction_ID) AS Purchase_Frequency,
    ROUND(SUM(Net_Amount_INR), 2) AS Total_Spent_INR
FROM retail_shopping
GROUP BY Customer_ID, City, Gender
ORDER BY Total_Spent_INR DESC
LIMIT 10;
