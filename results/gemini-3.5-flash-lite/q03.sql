SELECT 
    c.FirstName, 
    c.LastName, 
    SUM(i.Total) AS TotalSpending
FROM Customer c
JOIN Invoice i ON c.CustomerId = i.CustomerId
GROUP BY c.CustomerId, c.FirstName, c.LastName
ORDER BY TotalSpending DESC
LIMIT 5;
