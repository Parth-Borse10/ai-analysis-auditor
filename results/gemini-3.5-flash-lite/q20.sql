SELECT 
    c.CustomerId, 
    c.FirstName, 
    c.LastName, 
    COUNT(DISTINCT t.GenreId) AS UniqueGenresCount
FROM Customer c
JOIN Invoice i ON c.CustomerId = i.CustomerId
JOIN InvoiceLine il ON i.InvoiceId = il.InvoiceId
JOIN Track t ON il.TrackId = t.TrackId
GROUP BY c.CustomerId, c.FirstName, c.LastName
ORDER BY UniqueGenresCount DESC
LIMIT 5;
