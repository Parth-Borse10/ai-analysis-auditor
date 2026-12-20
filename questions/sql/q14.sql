WITH monthly AS (
    SELECT strftime('%Y-%m', InvoiceDate) AS Month,
           ROUND(SUM(Total), 2) AS Revenue
    FROM Invoice
    GROUP BY Month
)
SELECT Month,
       Revenue,
       LAG(Revenue) OVER (ORDER BY Month) AS PrevRevenue,
       ROUND(Revenue - LAG(Revenue) OVER (ORDER BY Month), 2) AS Change
FROM monthly
ORDER BY Month;