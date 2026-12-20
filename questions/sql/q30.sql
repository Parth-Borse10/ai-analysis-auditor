SELECT c.CustomerId,
       c.FirstName || ' ' || c.LastName AS Customer
FROM Customer c
WHERE EXISTS (
    SELECT 1
    FROM Invoice i
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    JOIN Track t ON t.TrackId = il.TrackId
    JOIN Genre g ON g.GenreId = t.GenreId
    WHERE i.CustomerId = c.CustomerId AND g.Name = 'Jazz'
)
AND EXISTS (
    SELECT 1
    FROM Invoice i
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    JOIN Track t ON t.TrackId = il.TrackId
    JOIN Genre g ON g.GenreId = t.GenreId
    WHERE i.CustomerId = c.CustomerId AND g.Name = 'Metal'
)
ORDER BY c.CustomerId;