SELECT t.Name AS track,
    ROUND(SUM(il.UnitPrice * il.Quantity), 2) AS revenue
FROM track t
JOIN InvoiceLine il ON il.TrackId = t.TrackId
GROUP BY t.TrackId
ORDER BY revenue DESC, t.TrackId
LIMIT 5;