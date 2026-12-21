SELECT 
    c.CustomerId,
    c.FirstName,
    c.LastName,
    CAST(JULIANDAY(MAX(i.InvoiceDate)) - JULIANDAY(MIN(i.InvoiceDate)) AS INTEGER) AS SpanInDays
FROM Customer c
JOIN Invoice i ON c.CustomerId = i.CustomerId
GROUP BY c.CustomerId, c.FirstName, c.LastName
ORDER BY SpanInDays DESC
LIMIT 5;
