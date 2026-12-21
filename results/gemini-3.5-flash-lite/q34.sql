SELECT 
    strftime('%Y', i.InvoiceDate) AS Year,
    COUNT(DISTINCT i.InvoiceId) AS InvoiceCount
FROM Invoice i
JOIN InvoiceLine il ON i.InvoiceId = il.InvoiceId
JOIN Track t ON il.TrackId = t.TrackId
GROUP BY i.InvoiceId, Year
HAVING COUNT(DISTINCT t.GenreId) >= 3;
