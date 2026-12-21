WITH YearlyRevenue AS (
    SELECT 
        strftime('%Y', InvoiceDate) AS Year,
        SUM(Total) AS Revenue
    FROM Invoice
    GROUP BY Year
),
RevenueWithLag AS (
    SELECT 
        Year,
        Revenue,
        LAG(Revenue) OVER (ORDER BY Year) AS PrevRevenue
    FROM YearlyRevenue
)
SELECT 
    Year,
    Revenue,
    CASE 
        WHEN PrevRevenue IS NULL OR PrevRevenue = 0 THEN NULL
        ELSE ROUND(((Revenue - PrevRevenue) / PrevRevenue) * 100, 2)
    END AS PercentageGrowth
FROM RevenueWithLag;
