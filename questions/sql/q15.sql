WITH monthly AS (
    SELECT strftime('%Y-%m', InvoiceDate) AS Month,
           ROUND(SUM(Total), 2) AS Revenue
    FROM Invoice
    GROUP BY Month
)
SELECT Month,
       Revenue,
       ROUND(SUM(Revenue) OVER (
           ORDER BY Month
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ), 2) AS CumulativeRevenue
FROM monthly
ORDER BY Month;