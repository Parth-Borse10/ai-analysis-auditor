WITH CustomerSpend AS (
    SELECT 
        c.CustomerId,
        SUM(i.Total) AS TotalSpend
    FROM Customer c
    JOIN Invoice i ON c.CustomerId = i.CustomerId
    GROUP BY c.CustomerId
),
Quartiles AS (
    SELECT 
        CustomerId,
        TotalSpend,
        NTILE(4) OVER (ORDER BY TotalSpend ASC) AS SpendQuartile
    FROM CustomerSpend
)
SELECT 
    SpendQuartile,
    COUNT(CustomerId) AS CustomerCount,
    MIN(TotalSpend) AS LowestSpend,
    MAX(TotalSpend) AS HighestSpend
FROM Quartiles
GROUP BY SpendQuartile
ORDER BY SpendQuartile;
