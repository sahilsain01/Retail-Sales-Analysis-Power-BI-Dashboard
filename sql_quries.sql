-- ================================================
-- Sales Exposure Analysis — SQL Queries
-- Database: MySQL | Table: sales
-- ================================================

-- Query 1: KPI Summary by Region & Category
SELECT 
    Region, Category,
    ROUND(SUM(Sales), 2)   AS Total_Sales,
    ROUND(SUM(Target), 2)  AS Total_Target,
    ROUND((SUM(Target) - SUM(Sales)) / SUM(Target) * 100, 2) AS Exposure_Gap_Pct
FROM sales
WHERE Target > Sales
GROUP BY Region, Category
ORDER BY Exposure_Gap_Pct DESC;

-- Query 2: High Exposure Areas (>=12%)
SELECT 
    Region, State, Category,
    ROUND(AVG(Exposure_Gap_), 2) AS Exposure_Gap_Pct
FROM sales
WHERE Target > Sales
GROUP BY Region, State, Category
HAVING Exposure_Gap_Pct >= 12
ORDER BY Exposure_Gap_Pct DESC;

-- Query 3: Monthly Trend
SELECT 
    Month, Region,
    ROUND(SUM(Sales), 2)   AS Monthly_Sales,
    ROUND(SUM(Target), 2)  AS Monthly_Target,
    COUNT(Order_ID)        AS Total_Orders
FROM sales
GROUP BY Month, Region
ORDER BY Month ASC;

-- Query 4: Top 5 Products
SELECT 
    Product, Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    SUM(Units_Sold)      AS Total_Units
FROM sales
GROUP BY Product, Category
ORDER BY Total_Sales DESC
LIMIT 5;

-- Query 5: Customer Segment Analysis
SELECT 
    Customer_Segment,
    ROUND(SUM(Sales), 2)  AS Total_Sales,
    ROUND(SUM(Target), 2) AS Total_Target,
    ROUND((SUM(Target) - SUM(Sales)) / SUM(Target) * 100, 2) AS Exposure_Gap_Pct,
    COUNT(Order_ID)       AS Total_Orders
FROM sales
GROUP BY Customer_Segment
ORDER BY Total_Sales DESC;