SELECT 
    strftime('%Y', MIN(i.InvoiceDate)) AS Year,
    COUNT(DISTINCT c.CustomerId) AS NewCustomers
FROM Customer c
JOIN Invoice i ON c.CustomerId = i.CustomerId
GROUP BY c.CustomerId
ORDER BY Year;
