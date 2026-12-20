WITH spend AS (
    SELECT c.CustomerId,
           c.FirstName || ' ' || c.LastName AS Customer,
           c.Country,
           ROUND(SUM(i.Total), 2) AS TotalSpent
    FROM Customer c
    JOIN Invoice i ON i.CustomerId = c.CustomerId
    GROUP BY c.CustomerId
),
ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY Country
               ORDER BY TotalSpent DESC, CustomerId
           ) AS rn
    FROM spend
)
SELECT Country, Customer, TotalSpent
FROM ranked
WHERE rn = 1
ORDER BY Country;