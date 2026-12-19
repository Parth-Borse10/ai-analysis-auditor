WITH customer_spend AS (
    SELECT c.CustomerId, c.Country, SUM(i.Total) AS Spend
    FROM Customer c
    JOIN Invoice i ON i.CustomerId = c.CustomerId
    GROUP BY c.CustomerId, c.Country
)
SELECT
    Country,
    COUNT(*) AS Customers,
    ROUND(AVG(Spend), 2) AS AvgSpendPerCustomer
FROM customer_spend
GROUP BY Country
ORDER BY AvgSpendPerCustomer DESC, Country;
