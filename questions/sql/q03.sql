SELECT
    c.CustomerId,
    c.FirstName || ' ' || c.LastName AS customer,
    ROUND(SUM(i.Total), 2) AS total_spent
FROM Customer c
JOIN Invoice i ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId, c.FirstName, c.LastName
ORDER BY total_spent DESC, c.CustomerId
LIMIT 5;