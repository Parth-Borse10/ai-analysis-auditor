WITH per_invoice AS (
    SELECT i.InvoiceId,
           strftime('%Y', i.InvoiceDate) AS Year,
           COUNT(DISTINCT t.GenreId) AS Genres
    FROM Invoice i
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    JOIN Track t ON t.TrackId = il.TrackId
    GROUP BY i.InvoiceId
)
SELECT Year,
       COUNT(*) AS Invoices
FROM per_invoice
WHERE Genres >= 3
GROUP BY Year
ORDER BY Year;