SELECT OrderCount, COUNT(*) AS CustomerCount
FROM (
    SELECT c.CustomerId, COUNT(i.InvoiceId) AS OrderCount
    FROM Customer c
    LEFT JOIN Invoice i ON c.CustomerId = i.CustomerId
    GROUP BY c.CustomerId
)
GROUP BY OrderCount
ORDER BY OrderCount;
