SELECT c.CustomerId,
       c.FirstName || ' ' || c.LastName AS Customer,
       COUNT(DISTINCT t.GenreId) AS GenresBought
FROM Customer c
JOIN Invoice i ON i.CustomerId = c.CustomerId
JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
JOIN Track t ON t.TrackId = il.TrackId
GROUP BY c.CustomerId
ORDER BY GenresBought DESC, c.CustomerId
LIMIT 5;