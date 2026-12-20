WITH spend AS (
    SELECT CustomerId, ROUND(SUM(Total), 2) AS Spent
    FROM Invoice
    GROUP BY CustomerId
),
tiles AS (
    SELECT CustomerId,
           Spent,
           NTILE(4) OVER (ORDER BY Spent DESC, CustomerId) AS Quartile
    FROM spend
)
SELECT Quartile,
       COUNT(*) AS Customers,
       MIN(Spent) AS MinSpent,
       MAX(Spent) AS MaxSpent
FROM tiles
GROUP BY Quartile
ORDER BY Quartile;