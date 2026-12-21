SELECT al.AlbumId, al.Title, ROUND(SUM(il.UnitPrice * il.Quantity), 2) AS revenue
FROM Album al
JOIN Track t ON t.AlbumId = al.AlbumId
JOIN InvoiceLine il ON il.TrackId = t.TrackId
GROUP BY al.AlbumId
ORDER BY revenue DESC, al.AlbumId
LIMIT 5;