WITH MonthlyRevenue AS (
    SELECT 
        strftime('%Y-%m', InvoiceDate) AS Month,
        SUM(Total) AS Revenue
    FROM Invoice
    GROUP BY strftime('%Y-%m', InvoiceDate)
)
SELECT 
    Month,
    Revenue,
    SUM(Revenue) OVER (ORDER BY Month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS CumulativeRevenue
FROM MonthlyRevenue
ORDER BY Month;
