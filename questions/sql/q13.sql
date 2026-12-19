WITH customer_spend AS (
    SELECT
        c.CustomerId,
        c.FirstName || ' ' || c.LastName AS Customer,
        SUM(i.Total) AS Spend
    FROM Customer c
    JOIN Invoice i ON i.CustomerId = c.CustomerId
    GROUP BY c.CustomerId, c.FirstName, c.LastName
)
SELECT
    CustomerId,
    Customer,
    ROUND(Spend, 2) AS Spend
FROM customer_spend
WHERE Spend > (SELECT AVG(Spend) FROM customer_spend)
ORDER BY Spend DESC, CustomerId;