SELECT 
    c.FirstName, 
    c.LastName, 
    SUM(i.Total) AS TotalSpent
FROM Customer c
JOIN Invoice i ON c.CustomerId = i.CustomerId
WHERE strftime('%Y', i.InvoiceDate) = '2012'
GROUP BY c.CustomerId, c.FirstName, c.LastName
HAVING SUM(i.Total) > 10;
